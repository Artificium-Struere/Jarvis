"""JARVIS's Debian box (epic E7): the Windows-side manager.

    python linux\\box.py install          download the latest image and create the box
    python linux\\box.py check            prove the box works and the seal holds
    python linux\\box.py login            sign Claude Code in, inside the box (once)
    python linux\\box.py shell            take over: a Linux terminal inside the box
    python linux\\box.py ask "..."        hand a task to Claude Code inside the box
    python linux\\box.py run -- CMD...    run one command inside the box
    python linux\\box.py status           is it installed, running, which image
    python linux\\box.py stop             shut the box down
    python linux\\box.py reset            wipe the box and rebuild it from the image

The box is a WSL2 distro named "jarvis", imported from jarvis-box.tar.gz, which
GitHub Actions builds from linux/Dockerfile and publishes as a GitHub Release.
It cannot see Windows: no C: drive, no Windows programs (see linux/rootfs/etc/wsl.conf).
Standard library only, so it runs before anything else is installed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DISTRO = "jarvis"
USER = "jarvis"
REPO = os.environ.get("JARVIS_REPO", "Artificium-Struere/Jarvis")
API = os.environ.get("JARVIS_GITHUB_API", "https://api.github.com")
WSL = os.environ.get("JARVIS_WSL", "wsl.exe")
ASSET = "jarvis-box.tar.gz"
TAG_PREFIX = "box-"
DATA = Path(os.environ.get("LOCALAPPDATA", Path.home() / ".local" / "share")) / "Jarvis"
BOX_DIR = DATA / "box"
IMAGE_DIR = DATA / "images"
MAX_FAILURES = 3          # agent rule 8: stop after 3 identical failures


def die(message: str, hint: str = "") -> int:
    print(f"\n  STOPPED: {message}")
    if hint:
        print(f"  {hint}")
    print()
    return 1


# ------------------------------------------------------------------- wsl ---
def wsl(*args: str, input: str | None = None, capture: bool = True) -> subprocess.CompletedProcess:
    env = dict(os.environ, WSL_UTF8="1")      # otherwise wsl.exe prints UTF-16
    try:
        return subprocess.run([WSL, *args], input=input, text=True, env=env,
                              capture_output=capture, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        raise SystemExit(die("WSL is not installed on this PC.",
                             "Run in an admin terminal: wsl --install --no-distribution, then restart."))


def in_box(script: str, capture: bool = True) -> subprocess.CompletedProcess:
    """Run a bash script inside the box as the jarvis user. The script goes in on
    stdin, so nothing typed by Kev or Claude is ever re-quoted by wsl.exe."""
    return wsl("-d", DISTRO, "-u", USER, "--cd", "~", "--", "bash", "-l", "-s",
               input=script, capture=capture)


def installed() -> bool:
    out = wsl("-l", "-q")
    return DISTRO in [line.strip().strip("\x00") for line in out.stdout.splitlines()]


def need_box() -> None:
    if not installed():
        raise SystemExit(die("JARVIS's Linux box is not installed.", "Run: python linux\\box.py install"))


# ---------------------------------------------------------------- github ---
def github_token() -> str | None:
    """A token for the private repo: GITHUB_TOKEN, else whatever Git already uses
    for github.com (Git Credential Manager). Never printed, never stored."""
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    try:
        out = subprocess.run(["git", "credential", "fill"], input="protocol=https\nhost=github.com\n\n",
                             text=True, capture_output=True, timeout=60)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None
    for line in out.stdout.splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1]
    return None


def request(url: str, token: str | None, accept: str = "application/vnd.github+json") -> urllib.request.Request:
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "jarvis-box"})
    if token:
        # Unredirected: the asset download redirects to a signed storage URL,
        # which rejects a second Authorization header.
        req.add_unredirected_header("Authorization", f"Bearer {token}")
    return req


def latest_release(token: str | None) -> dict:
    with urllib.request.urlopen(request(f"{API}/repos/{REPO}/releases?per_page=30", token), timeout=30) as r:
        releases = json.load(r)
    for rel in releases:                      # newest first
        if rel.get("tag_name", "").startswith(TAG_PREFIX) and not rel.get("draft"):
            return rel
    raise SystemExit(die("No box image has been published yet.",
                         "GitHub Actions publishes one when linux/ changes on main."))


def download(asset: dict, dest: Path, token: str | None) -> None:
    tmp = dest.with_suffix(".part")
    with urllib.request.urlopen(request(asset["url"], token, "application/octet-stream"), timeout=60) as r, \
            open(tmp, "wb") as f:
        total, done, last = int(r.headers.get("Content-Length") or asset.get("size") or 0), 0, 0.0
        while chunk := r.read(1 << 20):
            f.write(chunk)
            done += len(chunk)
            if time.monotonic() - last > 0.5 and total:
                print(f"\r  downloading {done >> 20} / {total >> 20} MB", end="", flush=True)
                last = time.monotonic()
    print(f"\r  downloaded {done >> 20} MB{' ' * 20}")
    tmp.replace(dest)


def fetch_image() -> tuple[Path, str]:
    """Download the newest published image (or reuse a verified copy). Returns path and tag."""
    token = github_token()
    try:
        rel = latest_release(token)
    except urllib.error.HTTPError as exc:
        raise SystemExit(die(f"GitHub refused the release lookup ({exc.code}).",
                             "Sign in to GitHub with git once (git fetch in the Jarvis folder), or set GITHUB_TOKEN."))
    tag = rel["tag_name"]
    assets = {a["name"]: a for a in rel.get("assets", [])}
    if ASSET not in assets or ASSET + ".sha256" not in assets:
        raise SystemExit(die(f"Release {tag} is missing {ASSET} or its checksum."))
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    image = IMAGE_DIR / f"{tag}.tar.gz"

    with urllib.request.urlopen(request(assets[ASSET + ".sha256"]["url"], token, "application/octet-stream"),
                                timeout=60) as r:
        expected = r.read().decode().split()[0].lower()

    if image.exists() and sha256(image) == expected:
        print(f"  image {tag}: already downloaded, checksum OK")
        return image, tag
    failures: list[str] = []
    while len(failures) < MAX_FAILURES:        # rule 8: give up after 3 failed tries
        try:
            print(f"  image {tag}")
            download(assets[ASSET], image, token)
            if sha256(image) == expected:
                print("  checksum OK")
                return image, tag
            image.unlink()
            failures.append("checksum mismatch")
        except (urllib.error.URLError, OSError) as exc:
            failures.append(str(exc))
        print(f"  attempt {len(failures)} failed: {failures[-1]}")
    raise SystemExit(die(f"Could not download the image after {MAX_FAILURES} tries: {failures[-1]}",
                         "Check the network, or download it from the GitHub release and use --image FILE."))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


# -------------------------------------------------------------- commands ---
def cmd_install(args) -> int:
    if installed():
        return die("The box is already installed.", "To rebuild it: python linux\\box.py reset")
    if args.image:
        image, tag = Path(args.image), Path(args.image).name
        if not image.exists():
            return die(f"No file at {image}")
    else:
        image, tag = fetch_image()
    BOX_DIR.mkdir(parents=True, exist_ok=True)
    print(f"  creating the box from {tag} (about a minute)...")
    out = wsl("--import", DISTRO, str(BOX_DIR), str(image), "--version", "2")
    if out.returncode != 0:
        return die("WSL could not create the box.", (out.stdout + out.stderr).strip())
    print("  box created. Checking it...\n")
    code = cmd_check(args)
    if code == 0:
        print("Next: python linux\\box.py login   (sign Claude Code in, once)")
    return code


CHECK_SCRIPT = r"""
ok()   { echo "$1|OK|$2"; }
bad()  { echo "$1|FAILED|$2"; }
info() { echo "$1|INFO|$2"; }

if awk '$2 ~ "^/mnt/[a-z]$"' /proc/mounts | grep -q .; then bad "seal: C: drive" "Windows drives are mounted"
else ok "seal: C: drive" "not mounted"; fi

# WSL registers Windows-program support as WSLInterop and, on newer builds, WSLInterop-late.
if grep -qx enabled /proc/sys/fs/binfmt_misc/WSLInterop* 2>/dev/null; then bad "seal: Windows apps" "Windows programs can be launched"
else ok "seal: Windows apps" "blocked"; fi

case ":$PATH:" in *:/mnt/*) bad "seal: Windows PATH" "Windows folders on PATH";; *) ok "seal: Windows PATH" "not passed in";; esac

[ "$(id -un)" = jarvis ] && [ "$(id -u)" != 0 ] && ok "user" "jarvis (not root)" || bad "user" "running as $(id -un)"

v=$(claude --version 2>/dev/null) && ok "claude code" "$v" || bad "claude code" "not found"

if curl -sSfI --max-time 10 https://deb.debian.org/debian/ -o /dev/null 2>/dev/null; then ok "internet" "reachable"
else bad "internet" "cannot reach deb.debian.org"; fi

[ -s ~/.claude/.credentials.json ] && info "claude login" "signed in" || info "claude login" "not signed in yet: python linux\\box.py login"
info "image" "$(cat /etc/jarvis-box-version 2>/dev/null || echo unknown)"
"""


def cmd_check(args) -> int:
    need_box()
    out = in_box(CHECK_SCRIPT)
    rows = [line.split("|", 2) for line in out.stdout.splitlines() if line.count("|") == 2]
    if not rows:
        return die("The box did not answer.", (out.stderr or "").strip() or "Try: python linux\\box.py reset")
    print("=" * 62)
    failed = False
    for name, state, detail in rows:
        print(f"  {name:<20} {state:<7} {detail}")
        failed |= state == "FAILED"
    print("=" * 62)
    if failed:
        print("Fix the failures above. If the seal failed, do not use the box: python linux\\box.py reset")
        return 1
    print("Box is good.")
    return 0


def cmd_login(args) -> int:
    need_box()
    print("Claude Code opens inside the box. Sign in, then type /exit to come back.\n")
    return in_box("exec claude", capture=False).returncode


def cmd_shell(args) -> int:
    need_box()
    print("You're in JARVIS's Linux box. Type exit to leave.\n")
    env = dict(os.environ, WSL_UTF8="1")
    return subprocess.call([WSL, "-d", DISTRO, "-u", USER, "--cd", "~"], env=env)


def cmd_ask(args) -> int:
    need_box()
    prompt = " ".join(args.prompt).strip()
    if not prompt:
        return die("Nothing to ask.", 'Example: python linux\\box.py ask "write a hello world in Rust and run it"')
    if in_box("test -s ~/.claude/.credentials.json").returncode != 0:
        return die("Claude Code isn't signed in inside the box yet.", "Run once: python linux\\box.py login")
    # The prompt travels on stdin and is read with "$(cat)": never spliced into a command line.
    script = 'cd ~/work && claude -p --dangerously-skip-permissions "$(cat <<\'__JARVIS_PROMPT__\'\n' \
             + prompt.replace("__JARVIS_PROMPT__", "") + "\n__JARVIS_PROMPT__\n)\" < /dev/null\n"
    return in_box(script, capture=False).returncode


def cmd_run(args) -> int:
    need_box()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        return die("Nothing to run.", "Example: python linux\\box.py run -- uname -a")
    env = dict(os.environ, WSL_UTF8="1")
    return subprocess.call([WSL, "-d", DISTRO, "-u", USER, "--cd", "~", "--", *command], env=env)


def cmd_status(args) -> int:
    if not installed():
        print("  box: not installed   (python linux\\box.py install)")
        return 0
    state = "stopped"
    for line in wsl("-l", "-v").stdout.splitlines():
        parts = line.replace("*", " ").split()
        if parts[:1] == [DISTRO] and len(parts) >= 2:
            state = parts[1].lower()
    print(f"  box: installed, {state}")
    if state == "running":
        print(f"  image: {in_box('cat /etc/jarvis-box-version').stdout.strip() or 'unknown'}")
    print(f"  files: \\\\wsl$\\{DISTRO}   (you can browse in; the box cannot browse out)")
    return 0


def cmd_stop(args) -> int:
    need_box()
    wsl("--terminate", DISTRO)
    print("  box stopped.")
    return 0


def cmd_reset(args) -> int:
    need_box()
    if not args.yes:
        print("This wipes everything inside JARVIS's Linux box and rebuilds it from the image.")
        if input('Type "reset" to continue: ').strip().lower() != "reset":
            print("  cancelled, nothing changed.")
            return 1
    out = wsl("--unregister", DISTRO)
    if out.returncode != 0:
        return die("WSL could not remove the old box.", (out.stdout + out.stderr).strip())
    print("  old box removed.")
    return cmd_install(args)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="box.py", description="JARVIS's Debian box.")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("install", "reset"):
        sp = sub.add_parser(name)
        sp.add_argument("--image", help="use a downloaded jarvis-box.tar.gz instead of fetching")
        if name == "reset":
            sp.add_argument("--yes", action="store_true", help="do not ask to confirm")
    for name in ("check", "login", "shell", "status", "stop"):
        sub.add_parser(name)
    sp = sub.add_parser("ask")
    sp.add_argument("prompt", nargs=argparse.REMAINDER)
    sp = sub.add_parser("run")
    sp.add_argument("command", nargs=argparse.REMAINDER)
    args = p.parse_args(argv)
    return globals()[f"cmd_{args.cmd}"](args)


if __name__ == "__main__":
    sys.exit(main())
