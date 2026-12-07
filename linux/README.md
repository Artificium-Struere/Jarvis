# JARVIS's Debian box (epic E7)

JARVIS gets its own Linux machine. Claude Code works inside it with no
permission prompts, because it is sealed off from your PC. The worst it can
break is the box itself, and one command rebuilds the box.

- **Recipe:** `linux/Dockerfile`, `provision.sh`, `rootfs/`, all in this repo.
- **Built by:** GitHub Actions (`.github/workflows/jarvis-box.yml`). Pull requests
  get a test build. Every change to `linux/` on `main` publishes a new
  `jarvis-box.tar.gz` as a GitHub Release (`box-YYYYMMDD-<sha>`).
- **Runs as:** a WSL2 distro named `jarvis` on your PC, stored in
  `%LOCALAPPDATA%\Jarvis\box`.

## The seal

Set in `rootfs/etc/wsl.conf` and verified by `box.py check`:

| | |
|---|---|
| Your C: drive | not mounted |
| Windows programs | cannot be launched from the box |
| Windows PATH | not passed in |
| Internet | on |
| Claude Code | runs as user `jarvis`, never root, with bypass permissions |

You can always look in: open `\\wsl$\jarvis` in File Explorer, or use `box.py shell`.
The box can't look out.

## First time (on Windows)

WSL2 must be installed once. In an **admin** terminal, run `wsl --install --no-distribution`,
then restart the PC.

Then, in the Jarvis folder:

```bat
python linux\box.py install     :: downloads the newest image, creates the box, checks the seal
python linux\box.py login       :: sign Claude Code in inside the box, then type /exit
python linux\box.py ask "write a python script that prints the first 20 primes, then run it"
```

The download comes from this repo's GitHub Releases. The repo is private, so
`box.py` uses the GitHub sign-in that Git already has (or `GITHUB_TOKEN`).

## Everyday commands

| Command | What it does |
|---|---|
| `box.py check` | proves the box works and the seal holds (OK / FAILED per line) |
| `box.py shell` | take over: a Linux terminal inside the box |
| `box.py ask "..."` | give Claude Code a task inside the box |
| `box.py run -- CMD` | run one command inside the box |
| `box.py status` | installed? running? which image? |
| `box.py stop` | shut it down |
| `box.py reset` | wipe it and rebuild from the newest image (asks first) |

Voice control ("Hey Jarvis, …") comes with epic E3, the Claude bridge, which calls `box.py ask`.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `WSL is not installed` | admin terminal: `wsl --install --no-distribution`, restart |
| `GitHub refused the release lookup` | run `git fetch` in the Jarvis folder once so Git signs in, or set `GITHUB_TOKEN` |
| `No box image has been published yet` | the GitHub Action hasn't run on `main` yet |
| a `seal:` line says FAILED | don't use the box. Run `box.py reset`. If it fails again, report it |
| `internet FAILED` | the PC is offline, or a VPN or firewall is blocking WSL |
