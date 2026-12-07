# harness.md

The one source for this project. Every session reads this first.
Three parts: 1 The play, 2 Status, 3 Model log.

---

# Part 1: The play

The Super Harness Book. State Mint mastermind, Nov 8, 2026.
Copied in by Apply. Changed only by the new model pass (below), never edited ad hoc.

## The idea

A mini harness (mh) is one phase of four steps. The super harness (SH) chains
all four in a ring. Post feeds the next Prelim, so lessons become rules before
the next build starts.

- **mh1 Prelim**: Discovery, Concept, Proposal, Contract. Stops: price, client signs.
- **mh2 Design**: Wireframes, Prototype, Walkthrough, Freeze. Stop: client signs off.
- **mh3 Dev**: Branch, Push, Merge, Deploy. Stop: the gates.
- **mh4 Post**: Code sweep, Security sweep, Post mortem, Upskill. Stop: builder approves new rules.

16 steps, 5 human stops. The agent runs the rest. mh2.3 means mini 2, step 3.

## Run it local

Run your agent on your own machine, not in a cloud session. Local lets you turn
on bypass permissions (Claude Code: `--dangerously-skip-permissions`), so the
agent stops asking before every command and the ring runs at full speed.

Bypass skips the confirm clicks, not the STOPs. The 5 human stops and the mh3
gates still hold. Keep production keys out of reach until mh3.4.

## mh1 Prelim

What gets built, for whom, for how much.

1. **Discovery**: interview the owner. Count the real data (records, files,
   users). Name every user surface (sales, ops, customer, vendor): who uses it,
   the flow, the views.
2. **Concept**: one package staged into epics, plus the cut list.
3. **Proposal**: price and monthly running costs. **STOP: the builder sets the price.**
4. **Contract**: **STOP: the client signs.** No code before this.

Output: `scope.md`.
Exit: a signed scope with every surface named.

## mh2 Design

What it looks like, before a line of code.

1. **Wireframes**: a design canvas, every screen of every surface. Doc 1 of 3.
2. **Prototype**: clickable, real sample data. Doc 2 of 3.
3. **Walkthrough**: the client clicks through it. Log every change and fold it in.
4. **Freeze**: **STOP: client signs off.** New ideas go on a concepts canvas,
   never on the frozen target.

Output: canvas link, prototype link, freeze date.
Exit: a frozen design the build is checked against.

## mh3 Dev

The ship pipeline, one step per stage.

1. **Branch**: work on a side branch, never on main.
2. **Push**: on GitHub, PR opened.
3. **Merge**: PR lands in main. Preview builds on the PR, production on the merge.
4. **Deploy**: live on the client's domain. Doc 3 of 3: live vs design, side by side.

**The gates**: spending money, migrating the live database, app store
publishing, rotating keys, sending to a contact list. STOP on those, nothing else.

Verify: drive it in a browser and say what you saw. "It builds" isn't verification.
Exit: live, verified, matching the frozen design.

## mh4 Post

Where the ring closes.

1. **Code sweep**: dead code, drift from the design, tech debt.
2. **Security sweep**: keys, permissions, row level access. Every paid service
   has a named spend cap.
3. **Post mortem**: what broke, what it cost, what got learned twice.
4. **Upskill**: lessons become rules, skills and agent changes.
   **STOP: the builder approves new rules.**

Output: `post.md` and a diff of the rules.
Exit: the next mh1 starts smarter than this one.

## The four pillars

One Build Hub per client, four tabs. The ring fills them.

- **P1 Data KPIs**: PRs merged, PRs a day, lines shipped, agent and connector use. Fed by mh3, mh4.
- **P2 Projects**: every build, its step, who it waits on, three docs per app. Fed by every mh.
- **P3 Designs**: canvases, prototypes, live vs design, brand system and drift. Fed by mh2, mh3.4.
- **P4 Platforms**: every service, key names only, spend caps, state. Fed by mh1, mh4.2.

## Build Hub layout

Every build gets a Build Hub: the one place the client sees where the build is,
what it looks like and what it runs on. Make it at mh1.4, in the client's
brand, share it with the client's owner, and update it every time a build
changes step. Lay it out like this:

- **Top bar**: client logo, "Build Hub", tabs Overview, Projects, Designs, Platforms.
- **Overview**: four boxes, mh1 to mh4, each with its build count and names.
  Tap one for its steps, the builds at each, and the human stops. Then big
  numbers for shipping (PRs merged, PRs a day, lines shipped, migrations) and
  call counts for agents, skills and connectors.
- **Projects**: one line per build: build, step, where it runs, who it waits
  on. Tap for notes. Then the three docs per app, with "Owed" where one is missing.
- **Designs**: every design as a thumbnail in a phone or desktop frame, or a
  list. Filter, search, tap to preview. Then how to edit, the brand system,
  and a drift table.
- **Platforms**: one line per service: used for, login and key count masked,
  state. Tap for key names. Never values.

## Agent rules

1. Keep harness.md at the project root. It is the one source: read it at the start of every session.
2. Run every step that isn't a STOP. At a STOP, write the one thing the person does, and keep working on anything unblocked.
3. Report as the step: "CRM at mh3.3, next mh3.4." Never "done" without the step.
4. Never skip mh2. A build shipped before design still owes its three docs.
5. Key names only in docs, never values.
6. Every paid service gets a named spend cap the day it's wired.
7. Verify in the running app, not from a passing build.
8. Long jobs skip bad records into a log, stop after 3 identical failures, keep a running total.
9. At mh4.4, propose rule changes as a diff. The builder approves.
10. When a step finishes, move the build and update harness.md in the same pass.
11. Every client gets a Build Hub, made at mh1.4, shared with the client's owner.
12. Run locally with bypass permissions. Bypass never overrides a STOP or a gate.
13. When a new model ships, run the model update pass below before the next build.

## New model, new pass

When a new model ships, run one pass the same day:

1. **Read**: the new model's release notes, specs and prompting guidance from the source.
2. **Diff**: every place this play, skills, agent files and CLAUDE.md conflict with the new guidance.
3. **Patch**: rewrite to fit.
4. **Test**: rerun the Audit on one live build with the new model. Compare against the last audit.
5. **STOP builder**: approves the patch, same as mh4.4.

The patch lands in Part 1. The pass gets a line in Part 3.

## Shorthand

- mh1 to mh4: a mini harness. mh2.3 is mini 2, step 3.
- SH: the super harness, all four in the ring.
- mhNgo: run that mini to its end, no check ins. mh3go means take it live.
- P1 to P4: the Build Hub pillars.
- Three docs: canvas, prototype, live vs design.
- STOP: a step that is genuinely a person's.

---

# Part 2: Status

Client: Artificium Struere. Owner: Kev (owner, builder and only user, so Kev
answers every STOP in both roles).
Build Hub: `hub/build-hub.html`, published privately at https://claude.ai/artifact/6Bciomnfpr1QxqstS89fN7

`build | step | waits on | last updated`

JARVIS | mh3.3 (E7 Debian box merged Dec 7, image published as release box-20261207-ef0c4a5 (425 MB); E1: held at mh3.2 for Kev's PC test) | Kev: install the box on the PC (mh3.4): wsl --install once, then box.py install + login | Dec 7

### Step log

- Nov 9: Apply. Placed JARVIS from evidence: code at mh3.2 (PR #1 open, mergeable,
  no CI, never run on the Windows PC), with mh1 and mh2 owed. Ran mh1.1 Discovery and
  mh1.2 Concept → `scope.md`. Stopped at the mh1.3 STOP.
- Dec 7: mh1.3 STOP answered. Price $0 (internal build). Running cost $0 new per month.
  Claude Code spend cap: the current plan only, no extra usage.
- Dec 7: mh1.4 STOP answered. Kev signed `scope.md` as drafted and accepted the cut list.
  The six owner questions were left open, so the design uses safe DEFAULTs (listed in `scope.md`).
- Dec 7: mh2.1 Wireframes done. Doc 1 of 3, the canvas: 7 boards, one per surface S1 to S7.
  Canvas: https://claude.ai/artifact/21WArJUwwRkvey3c9dB28x (source in `design/canvas/`).
- Dec 7: mh2.2 Prototype done. Doc 2 of 3: the interactive "Prototype" board on the same
  canvas (press Play). It runs on sample data: wake, timer (fast lane), invoice move
  (Claude + spoken yes), hotkey, mute, unplugged mic, network down. Logic tested
  headless, not yet clicked by Kev.

- Dec 7: scope change. Kev asked for JARVIS to have its own Debian Linux, like Grok's,
  living inside JARVIS and hosted on Git. Back to mh1.4 for this one change: Amendment 1
  (epic E7, surface S8) was written into `scope.md`, and Kev signed it. The recipe goes in the repo,
  GitHub Actions builds the image, a Release hosts it, and it runs as a sealed WSL2 distro
  with no Windows file access and Claude Code inside with bypass on. Running cost stays $0,
  with the GitHub spending limit at $0. mh2.1 board S8 added to the canvas. The build
  stays at mh2.3.

- Dec 7: scope change. Kev asked for JARVIS to program itself in Linux, building new abilities
  on request. Amendment 2 (epic E8, surface S9) was written into `scope.md`, and Kev signed it.
  Abilities are built and run in the box. Each goes in as a GitHub PR opened by the core, and
  it goes live on a spoken "approve it". The builder may touch abilities only, never the core.
  The GitHub login stays on Windows. Canvas board S9 added. The build stays at mh2.3.

- Dec 7: Kev said "I want the Linux build". The mh2.4 freeze is **not signed**: that STOP is
  Kev's, and he hasn't said "freeze it". The agent built E7 on the working branch ahead
  of the freeze, at Kev's request. It stays unmerged, with no PR, until Kev signs off the freeze.
- Dec 7: order change, proposed. E7 (Debian box) is built standalone, ahead of E3. It works
  without voice through `linux/box.py`. Its voice hookup ("Hey Jarvis, ...") arrives with E3.
- Dec 7: E7 code on `ccr-5ef7f80d-8qrm4l`: `linux/Dockerfile`, `provision.sh`, `rootfs/`
  (the seal in wsl.conf, bypass settings, the box's CLAUDE.md), `linux/box.py` (install, check,
  login, shell, ask, run, status, stop, reset) and `.github/workflows/jarvis-box.yml`
  (PR: test build; main: publish a Release).
  Verified in this session: the real image builds (426 MB compressed, Claude Code 2.1.337
  inside), and box.py was run end to end against a Docker stand-in for wsl.exe and a mock
  GitHub release server. Download, checksum, the auth header stripped on the storage
  redirect, import, seal check, reset, cached image, wrong token, and prompt quoting all pass.
  Two bugs were found and fixed: the settings folder was owned by root, and the seal check
  missed WSLInterop-late. Not verified: real WSL on Windows. That happens at mh3.4 on Kev's PC.
- Dec 7: environment. This cloud environment (DATAROOM) now allows deb.debian.org and
  downloads.claude.ai, approved by Kev through the approval prompts, for test builds.

- Dec 7: **mh2.4 Freeze signed by Kev** ("freeze it"). The canvas is frozen as of version 11 (9 surface
  boards plus the prototype), with the DEFAULTs in scope.md accepted as they stand. New ideas go on a concepts canvas.
- Dec 7: mh3.2 Push. E7 PR opened from `ccr-5ef7f80d-8qrm4l` into `main`. It also carries harness.md,
  scope.md, the Build Hub source and the canvas source.

- Dec 7: mh3.3 Merge. PR #2 merged into main (ef0c4a5) by the agent at Kev's request ("can you do it
  for me"), after a green GitHub test build. Merging triggers the release build of the first box image.

### Waiting on Kev

- **mh3.4 (E7, Kev)**: on the PC, run `python linux\box.py install`, `login`, then `ask "..."`,
  and send the `check` output. That's the live verification. Doc 3 is written from it.
- **E1 (PR #1)**: held at mh3.2 until Kev's fresh-clone `check_audio.py` result arrives. He reported
  the local app "not working anymore".

---

# Part 3: Model log

`model | date | what changed`

No new model passes have run yet. Apply ran Nov 9, 2026, and copied in the play
unchanged.
