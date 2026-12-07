# JARVIS scope

Output of mh1 Prelim. Client: Artificium Struere. Owner and only user: Kev.
Status: **mh1 complete. Price set and scope signed Dec 7, 2026. Cut list accepted as drafted.**

---

## mh1.1 Discovery

These findings come from the evidence: the repo, PR #1, and its README and
config. This session had no live owner interview, so every point the code
can't answer is listed under "Questions for the owner" and still needs Kev's
answer before signing.

### What it is

An always-on voice assistant for Windows. It has a wake word, ears, a mouth and
hands. Claude Code (`claude -p`) is the brain. JARVIS does not reimplement file
search, shell or web tools. It hands those to Claude Code.

### Real data, counted

| Thing | Count | Source |
|---|---|---|
| Users | 1 (Kev) | `config.USER_NAME` |
| Machines | 1 Windows PC (not yet run there) | README "needs testing on your machine" |
| Wake models | 1 pretrained (`hey_jarvis`, onnx), downloaded at setup | `config.WAKE_MODEL` |
| Cached phrases | 3 (greeting, mic_error, offline), rendered at setup | `config.CACHED_PHRASES` |
| Stored records / memory files | 0 today. `memory/` is planned for step 6 | `config.MEMORY_DIR` |
| Code on PR #1 | 11 files, 1,003 lines | PR #1 |
| Code on main | 1 file (README) | `main` |

### User surfaces

Kev is the only user of every surface.

| # | Surface | Flow | Views / outputs | Epic |
|---|---|---|---|---|
| S1 | Voice | "Hey Jarvis" → instant cached greeting → (later) speak a request → spoken answer → back to listening | audio only: greeting, answers, error phrases | E1, E2 |
| S2 | Console | start `jarvis.py`, watch wake events, `--tune` shows the live score bar | banner, status lines, tune meter, loud STOPPED errors | E1 |
| S3 | Setup and diagnostics | `setup_assets.py` once, then `check_audio.py` when anything breaks | asset report; 4-layer check: devices, mic meter, playback, edge-tts | E1 |
| S4 | Claude Code bridge | voice request → allowlist check → `claude -p` with a resumed session → spoken summary | none of its own; it speaks through S1 | E3 |
| S5 | Desktop hands | Jarvis pastes, types into or focuses other windows | effects in other apps | E4 |
| S6 | Tray and hotkey | tray icon state, global hotkey to talk or mute, barge-in to interrupt | tray icon, tray menu, mute state | E5 |
| S7 | Memory and guardrails | `CLAUDE.md` rules, `memory/` notes, starts on boot | text files Kev can read and edit | E6 |
| S8 | JARVIS's Debian box | JARVIS starts its own sealed Debian Linux, Claude Code works inside it, results come back through JARVIS | spoken summaries; box status in tray and console | E7 |
| S9 | Ability builder | "Learn to…" → build and test in the box → PR → spoken summary → "approve it" → live; "remove…" undoes it | spoken summaries; PRs on GitHub; abilities listed in the tray | E8 |

### Questions for the owner

Kev signed as drafted without answering these. The mh2 canvas uses the safe defaults marked **Default** below, and the mh2.3 walkthrough confirms or changes each one.

1. Which tasks should the fast lane (E2) answer locally, and which go to Claude Code (E3)? **Default**: time, date, timers, mute and repeat stay local. Everything else goes to Claude Code.
2. What may the allowlist (E3) and desktop hands (E4) do without asking first, and what always needs a spoken confirm? **Default**: read-only actions run unasked. Anything that writes, sends, deletes or types into another app needs a spoken "yes".
3. Should transcripts or audio be kept? If so, where are they kept and for how long? **Default**: audio is never kept. Text transcripts stay in `memory/` for 7 days, on your machine only.
4. Which Claude Code plan runs E3, and what monthly usage ceiling is acceptable? (spend cap, rule 6) **Answered Dec 7**: the current plan only, no extra usage.
5. Which mic and speakers does it run on: a headset, or open speakers? This decides how much barge-in and echo work E5 needs. **Default**: open speakers, the harder case. The mic is closed while JARVIS speaks, and barge-in uses the hotkey.
6. Which Windows and Python versions? The README targets Python 3.11. It says 3.13 has patchy onnxruntime wheels. **Default**: Windows 11 and Python 3.11.

---

## mh1.2 Concept

One package, JARVIS, staged into six epics. These are the README's six steps.

| Epic | What | State of code |
|---|---|---|
| E1 | Wake word + cached greeting | on PR #1, unverified on target machine |
| E2 | Full voice round trip, fast lane (local faster-whisper transcription → reply) | not started |
| E3 | Claude Code bridge: allowlist, session resume | not started |
| E4 | `desktop.py`: paste / type / focus | not started |
| E5 | Tray icon, global hotkey, mute, barge-in | not started |
| E6 | `CLAUDE.md`, `memory/`, guardrails, start on boot | not started |
| E7 | JARVIS's own Debian box: recipe in the repo, image built on GitHub, runs sealed under WSL2, Claude Code inside with bypass on. Added Dec 7, lands after E3 | not started |
| E8 | Self-built abilities: Kev asks, Claude Code builds and tests the ability in the box, JARVIS opens a PR, Kev says "approve it", and it goes live. Added Dec 7, lands after E7 | not started |

### Cut list (proposed, Kev confirms at signing)

- Its own file search, shell or web tools. Claude Code does these.
- Cloud speech-to-text and paid TTS voices. The stack stays local and free.
- Custom wake word training. It uses the pretrained `hey_jarvis` model.
- Multi-user support, voice ID, and other machines (Mac, Linux, phone). JARVIS itself stays a Windows app. The E7 Debian box is its workspace, not a second home for JARVIS.
- A GUI beyond the tray icon.

---

## mh1.3 Proposal: STOP, builder sets the price

Draft monthly running costs, from the code:

| Service | Cost | Note |
|---|---|---|
| openWakeWord + onnxruntime | $0 | local |
| faster-whisper (E2) | $0 | local, one model download |
| edge-tts | $0 | free Microsoft neural voices, no key. This is an unofficial endpoint and may break or be withdrawn |
| Claude Code (E3) | already paid | Kev's existing plan. No metered API key. Needs a named usage ceiling (rule 6) |
| GitHub | $0 | existing account |
| GitHub Actions + Releases (E7) | $0 | builds and hosts the Debian image within the free tier. Spend cap: the GitHub spending limit stays at $0, so a build that runs over the free tier stops and doesn't bill |
| WSL2 + Debian (E7) | $0 | built into Windows, free |
| **Total new per month** | **$0** | |

**Price**: $0, internal build (set by Kev, Dec 7)
**Monthly running cost accepted**: $0 new per month
**Spend cap for Claude Code usage**: the current plan only. No extra metered usage. If the plan limit is hit, JARVIS says so and stops calling Claude.

## mh1.4 Contract: STOP, client signs

Signed. PR #1 stays held at mh3.2 until the design is frozen at mh2.4 (rule 4).

Signed (Kev, for Artificium Struere): Kev, signed as drafted  Date: Dec 7, 2026

---

## Amendment 1 (Dec 7): E7, JARVIS's own Debian box

Kev asked for JARVIS to have its own Debian Linux, like Grok's sandbox, living inside JARVIS and hosted on Git.

| Decision | Answer (Kev, Dec 7) |
|---|---|
| Where it lives | **Inside the JARVIS repo, as a recipe.** `linux/` holds the build steps. A GitHub Actions run builds the image and publishes it as a GitHub Release. JARVIS downloads it and runs it on the PC as a WSL2 distro named `jarvis`. Git stores the recipe and the image; the PC runs it. |
| What it can see of Windows | **Nothing.** C: is not mounted, Windows programs can't be launched from inside, and the Windows PATH is not passed in. Files go in and out only through JARVIS. |
| Where Claude Code runs | **Inside the box, with bypass permissions on.** It's safe because the worst it can break is the box, and JARVIS can rebuild it from the recipe in one step. Voice, tray, hotkey and desktop hands stay on Windows. |
| Reset | Saying "reset your Linux box", or using the tray menu, wipes the box and rebuilds it from the latest image. |
| Network | The box can reach the internet to install packages and fetch pages. |

Design rules this adds (checked at mh2.3):
- The box's Claude Code login stays inside the box. Key names only in docs, never values (rule 5).
- The bypass inside the box never overrides the yes rules. Anything JARVIS does to Windows (desktop hands, files coming back out) still needs a spoken yes.
- The Claude Code spend cap is unchanged: the current plan only.
- A build that fails 3 times the same way stops and alerts, never loops (rule 8).

Signed (Kev, for Artificium Struere): Kev, E7 signed  Date: Dec 7, 2026

---

## Amendment 2 (Dec 7): E8, JARVIS builds its own abilities

Kev asked for JARVIS to program itself using Linux, building the new abilities he asks for.

| Decision | Answer (Kev, Dec 7) |
|---|---|
| Where abilities run | **Inside the Debian box.** An ability that needs Windows, like typing into an app or saving a file, asks the core through the existing hands (E4), which keep the spoken-yes rule. |
| How one goes live | **Spoken approve plus a GitHub PR.** It's built on a branch `ability/<name>` and tested in the box. JARVIS opens a PR and says what it does and what it can touch. Kev says "approve it" (or merges on GitHub), and it goes live. |
| What it may change | **Abilities only.** The core (voice loop, rules, tray, hands, the ability loader itself) and `CLAUDE.md` are off limits to the builder. Core changes go through Kev and the normal ring. |

### How an ability is shaped

`abilities/<name>/` holds:
- `ability.toml`: the name, the phrases that trigger it, and what it needs. Needs come from a fixed list: `internet`, `hands.focus`, `hands.paste`, `hands.type`, `files.save`, `schedule`.
- `run.py`: the code, run inside the box.
- `test_ability.py`: its tests. It doesn't go live without passing tests.
- `README.md`: one paragraph JARVIS reads aloud when asking for approval.

### Guardrails enforced by the core (not by the builder)

- **The GitHub login stays on Windows.** The box has no GitHub credential. The core pulls the finished branch out of the box, checks it, pushes it and opens the PR.
- **Path check.** Before pushing, the core rejects any change outside `abilities/<name>/`.
- **Needs check.** At run time, an ability may use only the needs it declared and Kev approved. An undeclared request is refused and logged.
- **Merge only on Kev's word.** Only the core merges, and only after "approve it" or a GitHub merge by Kev. A private repo on a free GitHub plan can't enforce branch protection, so this rule lives in the core's code.
- **Paid services and keys stop.** An ability that needs a paid API or a new key stops and asks Kev for the key and a named spend cap first (rules 5 and 6).
- **Failed builds stop.** 3 identical build or test failures stop the attempt and report it, never loop (rule 8).
- **Undo.** "Remove the <name> ability" reverts its PR after a spoken yes.

Signed (Kev, for Artificium Struere): Kev, E8 signed  Date: Dec 7, 2026

---

## mh2.4 Freeze

Design frozen Dec 7, 2026 by Kev ("freeze it"): canvas version 11, with the DEFAULTs above accepted as they stand.
