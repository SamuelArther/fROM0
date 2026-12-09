# fROM0

**Every console. Built from zero.**

fROM0 (say it "from zero") is a family of video game console emulators. Every one of them is written from scratch. None of them is meant to borrow another emulator's code. (An audit on 2026-12-09 found that a few parts did: N64 graphics, the SNES sound chip, four PS2 parts and some GBA timing. Those are being rewritten from scratch; see [What is honestly not done yet](#what-is-honestly-not-done-yet).) Each one has to prove its accuracy by passing the real test suites the emulation community uses.

Website: **https://samuelarther.github.io/fROM0/**

> **Status:** the NES, SNES, N64 and PS1 emulators are in beta and playable. PS2 and GBA are in development. Everything else is planned. Nothing in fROM0 is called "released" until it is completely done. See [The release rule](#the-release-rule).

---

## Contents

1. [The mission, in one paragraph](#the-mission-in-one-paragraph)
2. [Why the name](#why-the-name)
3. [Who makes it, and how](#who-makes-it-and-how)
4. [The emulators](#the-emulators)
5. [The rules every emulator follows](#the-rules-every-emulator-follows)
6. [How accuracy is proven](#how-accuracy-is-proven)
7. [Netplay and own-view split-screen](#netplay-and-own-view-split-screen)
8. [Beyond the original hardware](#beyond-the-original-hardware)
9. [The release rule](#the-release-rule)
   - [The 1.0 checklist for each emulator](ROADMAP-1.0.md)
10. [Roadmap](#roadmap)
11. [What is honestly not done yet](#what-is-honestly-not-done-yet)
12. [Running them](#running-them)
13. [Repositories](#repositories)

---

## The mission, in one paragraph

Build an emulator for every console Samuel cares about, from the NES up to the PlayStation 2. Each one is written from zero, and each one is held to a single standard: **every accuracy test has to pass**. Each emulator ships with its own clean-room BIOS so it can run without one. Every emulator will also play online through a shared netplay system with room codes (in development). In split-screen games, each online player gets their *own* full screen instead of a quarter of one.

Samuel's goal, in his words: **accuracy, reliability, stability, and surpassing the original hardware**, with things like glitch fixes and netplay. The emulator is accurate underneath and better on top. First it matches the real console exactly, then it goes beyond it, and every improvement has to prove it doesn't break the game. No emulator is "released" until all of that is true.

## Why the name

**fROM0** reads three ways at once:

1. **"from 0"**: everything is built from zero.
2. **ROM**: the thing every emulator runs.
3. **The 0 at the end** matches the family. Many members already end in 0: Sprite0, NUS0, DMG0, Quad0, ASIC0, PSG0.

Each emulator is named after a piece of its own console's hardware:

| Emulator | Console | Named after |
|---|---|---|
| **Sprite0** | NES / Famicom Disk System | "sprite 0 hit", the NES PPU trick games use to split the screen |
| **Mode7** | Super Nintendo | Mode 7, the SNES graphics mode behind F-Zero and Mario Kart's spinning floors |
| **NUS0** | Nintendo 64 | NUS, the N64's internal code name (its model number is NUS-001) |
| **PSXP** | PlayStation | PSX, the PlayStation's original code name |
| **GS2** | PlayStation 2 | the GS, the PS2's Graphics Synthesizer chip |
| **Mode3** | Game Boy Advance | Mode 3, the GBA's bitmap graphics mode |
| **DMG0** | Game Boy / Game Boy Color | DMG-01, the original Game Boy's model number |
| **PVR2** | Dreamcast | its PowerVR2 graphics chip |
| **Quad0** | Sega Saturn | the Saturn's quad-based (not triangle-based) 3D |
| **ASIC0** | Sega CD | the Sega CD's custom ASIC graphics chip |
| **VA6** | Sega Genesis | VA6, a well-known Genesis motherboard revision |
| **PSG0** | Master System / Game Gear | the PSG sound chip they share |

## Who makes it, and how

**fROM0 is Samuel's project. He is its author.**

Every idea in it is Samuel's:

- the goal of building the whole family from scratch
- the name
- which consoles, and in what order
- every rule below: every test passes, clean-room BIOSes, no filters, the release rule
- the features, such as own-view split-screen netplay and the 4:3/native display flip
- the look of every emulator and of the website

He decides what gets built next, reviews what comes out, and catches problems. On the first day of the public previews, he spotted:

- swapped NES colors in a capture
- a flickering PS1 BIOS menu
- an audio/video sync problem in an N64 recording

**The code is written with [Claude Code](https://claude.com/claude-code)**, Anthropic's AI coding agent. Samuel runs several agents in parallel, usually one per console, and each works under his written rules:

- **A shared rulebook.** Every agent reads the same rules file before it starts: accuracy, git safety, no ROM or BIOS files in any repo, clean-room BIOS only, no windows or sound on Samuel's desktop, and keeping the laptop's fans quiet at night.
- **Resume notes.** Each agent keeps a detailed note of what is committed, what is only on disk, the test scores and the next steps. Work can be stopped and picked up again without losing anything.
- **Verify, then push.** An agent only pushes after the *whole* test suite passes in a clean, separate copy of the code, and only as a fast-forward. Nothing is force-pushed over another agent's work.
- **The tests decide, not the agent.** An agent saying "it works" doesn't count. A test ROM passing does. A test may only be skipped with written proof that the test itself disagrees with real hardware.

In short, Samuel is the architect, the product owner and the QA lead, and Claude Code is the engineering team working to his spec.

## The emulators

Numbers below are from each emulator's own test suite as of December 2026.

### Sprite0: NES + Famicom Disk System (beta)
- JavaScript. Runs as a desktop app and can also run in a browser.
- **AccuracyCoin 147/147**, the hardest modern NES accuracy test.
- Passes blargg's CPU, PPU, APU, timing and mapper suites, plus `holy_mapperel`, the MMC3 IRQ tests and others.
- **Famicom Disk System** support, with a **clean-room FDS BIOS** written from public documentation.
- The Zapper works, including Duck Hunt.
- Save states, and a games-folder picker.
- [Repository](https://github.com/SamuelArther/Sprite0)

### Mode7: Super Nintendo (beta)
- Rust.
- **142 test ROMs pass, 0 fail.** Each of the 22 skipped tests comes with written proof: it's either a music demo with nothing to check, or a test whose own reference picture can't match a real SNES.
- Special cartridge chips: Super FX, SA-1, DSP-1 to DSP-4, ST010/011, ST018 and Cx4, plus MSU-1 and the XBand keyboard. (S-DD1, SPC7110, OBC1 and S-RTC are still to do.)
- A **clean-room SPC700 boot ROM** (the SNES sound chip's only built-in code), written by a fresh agent from a behavior-only spec, never the real code. An earlier version didn't meet that bar and was replaced on 2026-12-09. See [CLEANROOM.md](https://github.com/SamuelArther/mode7/blob/main/CLEANROOM.md).
- Rewind, fast-forward, save states, and **own-view split-screen for Super Mario Kart** netplay.
- [Repository](https://github.com/SamuelArther/mode7)

### NUS0: Nintendo 64 (beta)
- Rust.
- **n64-systemtest 100%** and the **Dillon tests 26/26**.
- PeterLemon CPU tests 111/112. The last one, ExceptionCompareDisabled, needs RDRAM timing that has never been published. See [What is honestly not done yet](#what-is-honestly-not-done-yet).
- **Pixel-accurate RDP**: graphics are drawn the way the real chip draws them, not approximated (the same approach as angrylion/ares). PeterLemon RDP tests pass 124/129, with the other 5 proven against angrylion and older builds of the ROMs.
- A built-in boot (no PIF ROM needed), USB controllers and sound. Save states round-trip bit-exact.
- **Own-view netplay** for GoldenEye 007 and Perfect Dark, 2 to 4 players. A test proves that a machine drawing the extra views stays in exactly the same state as a plain one, every frame.
- [Repository](https://github.com/SamuelArther/nus0)

### PSXP: PlayStation (beta)
- Rust.
- The MDEC video decoder is pixel-exact. Passes amidog's CPU, COP0 and GTE suites, plus the getloc and disc-swap tests.
- Plays disc images (cue/bin, CHD and others) **or a real disc straight from the PC's CD drive**.
- Has its own **clean-room BIOS** with Samuel's boot-screen design.
- Known bugs are listed [below](#what-is-honestly-not-done-yet).
- [Repository](https://github.com/SamuelArther/psxp)

### GS2: PlayStation 2 (in development)
- Rust. The hardest console in the family: an Emotion Engine CPU, two vector units, the IOP (a PS1 CPU inside the PS2), the GS, the SPU2 and the IPU, all running together.
- Today it boots GTA III through its intro movies and into the credits with sound, and reaches the PS2's system menu.
- Memory cards are byte-exact with the real format.
- Passes 77 of the 78 public `ps2autotests`. The last one (the VU's EFU math unit) needs measurements from a real PS2. The measuring program is written and ready ([tools/hw/efu-sweep](https://github.com/SamuelArther/gs2/tree/main/tools/hw/efu-sweep)), but **Samuel doesn't own a PS2 yet**, so this test stays failing until he gets one. It will not be faked or skipped in the meantime.
- [Repository](https://github.com/SamuelArther/gs2)

### Mode3: Game Boy Advance (in development)
- Rust. Started December 2026, built alongside PS2.
- Target suites: jsmolka's gba-tests, ARMWrestler, FuzzARM, mGBA's suite, AGS, and the NanoBoyAdvance/alyosha timing tests.
- [Repository](https://github.com/SamuelArther/mode3)

### Coming next
DMG0 (Game Boy), PVR2 (Dreamcast), Quad0 (Saturn), ASIC0 (Sega CD), VA6 (Genesis) and PSG0 (Master System / Game Gear). Each has a placeholder repository, and each will follow exactly the same rules.

## The rules every emulator follows

These are Samuel's rules. They apply to every emulator and every agent:

1. **Every test passes. Timing tests too.** That's the bar, and there are no hidden "known failures" lists. The *only* allowed skip is a test that is proven wrong against real hardware, with the proof written next to the skip in the code. A test that can't pass *yet* (for example because the hardware data it needs has never been measured) is reported as an open failure, not a skip, and it keeps that emulator in beta.
2. **Accuracy first, then stability, then speed.** Shortcuts that make games "mostly work" are not allowed.
3. **Our own code.** Everything is written from public documentation (GBATEK, fullsnes, psx-spx, n64brew, PS2 docs) and from test results. No other emulator's code is copied.
4. **Clean-room BIOS for every console.** Each emulator gets its own built-in BIOS, written without ever disassembling or copying the real one. The genuine BIOS is still the default, if you have your own. Ours is the fallback, so the emulator works without one.
5. **No ROMs, BIOS files, ISOs or game files in any repository.** Ever. You use your own.
6. **Display:** 4:3, like a real TV, is the default. Native square pixels are available, with a live key to flip between them. **No smoothing or CRT filters**, just sharp pixels.
7. **Netplay for every console**, with own-view for every split-screen game.
8. **Better than the original, never at accuracy's cost.** Every enhancement is a toggle on top of the accurate core. See [Beyond the original hardware](#beyond-the-original-hardware).
9. **Commits are clean.** Small, verified, fast-forward only. Never force-pushed.
10. **Release rule:** see below.

## How accuracy is proven

Accuracy is never argued. It is measured. Each emulator runs the community's test ROMs automatically as part of `cargo test` (or `npm test` for Sprite0). Most suites report pass or fail on screen or in memory. Picture tests are compared against reference screenshots.

What a pass means, exactly:

- **A pass is evidence for what that suite tests**, not proof that every game, accessory and hardware revision is perfect. Scores are always given as exact numbers for a named suite (like "147/147 AccuracyCoin"), never as "100% accurate".
- **Missing is not passing.** Test ROMs and games aren't stored in the repositories, so on a fresh download most game-based tests have nothing to run. Results report PASS, FAIL, SKIP (proven wrong vs hardware) and MISSING (input not present) separately, and a strict verify mode fails if a required input is missing. *(Being added to every emulator now, after an outside code review pointed out that missing inputs used to look like passes.)*
- **Matching another emulator is not the same as matching hardware.** Where a reference comes from another emulator (like angrylion for N64 graphics), it's labeled as a comparison, not as hardware proof.

| Console | Main suites |
|---|---|
| NES | AccuracyCoin, blargg (CPU/PPU/APU/timing), nestest, holy_mapperel, MMC3/MMC5 tests, Tom Harte's CPU tests |
| SNES | PeterLemon's SNES tests, blargg/byuu SPC and timing tests, undisbeliever's tests, Super FX/SA-1/DSP coprocessor tests |
| N64 | n64-systemtest, Dillon's tests, PeterLemon's CPU/RSP/RDP tests (compared against angrylion) |
| PS1 | amidog's CPU/COP0/GTE tests, MDEC, GPU, CD-ROM and disc-swap tests |
| PS2 | ps2autotests, plus boot checks on real games |
| GBA | jsmolka gba-tests, ARMWrestler, FuzzARM, mGBA suite, AGS |

When a test can't pass because hardware data is missing, the gap is written down, not hidden. For example, the one N64 CPU test left needs RDRAM timing nobody has published. The plan is to measure it on Samuel's own N64 with a SummerCart64 and test ROMs we write.

## Netplay and own-view split-screen

All fROM0 emulators share one netplay system ([netplay repo](https://github.com/SamuelArther/netplay)):

- **Room codes.** One player makes a room and friends type the code. No accounts.
- **Matchmaker:** a small Cloudflare Worker with Durable Objects. It only introduces players. Game data goes **directly** between players (UDP hole punching), with a relay as backup.
- **Rollback netcode** with time sync and desync detection. Each emulator's state is hashed regularly to prove both players' games really match.
- **Own-view split-screen.** In a split-screen game like GoldenEye or Mario Kart, every online player sees *their own* view at full size instead of a quarter of the TV. Separate views online aren't a brand-new idea (a GoldenEye PC port has them too). fROM0's approach is to do it inside the emulator, for the original game: a second renderer re-draws each player's part of the screen from the console's real drawing commands at higher detail, without touching the game. The guarantee is **unchanged emulated state** (a test compares the game's state against an unmodified run every frame). It's not an unchanged *competitive* experience, since players can no longer see each other's screens. It only turns on for exact, known game revisions; anything else gets the normal view.
- **Free to run.** The server is on Cloudflare's free plan. To stay inside it, each person can start one online game every 15 minutes.

**Status: in development.** What works today, separately:

| Piece | Status |
|---|---|
| Matchmaker server (room codes, relay, limits) | live, checked by live tests |
| Netplay library (rollback, time sync, desync check, hole punching) | done, 43/43 tests, using a test program, not a real game |
| Own-view renderer | done for GoldenEye and Perfect Dark (N64) and Super Mario Kart (SNES), proven state-identical in local tests |
| Netplay inside the emulators (lobby, rollback on real games) | not yet |
| A real online game between two houses | not yet. This is the next big milestone (see [Roadmap](#roadmap)) |

## Beyond the original hardware

Accuracy is the foundation, not the ceiling. Once an emulator matches the real console, fROM0 goes past it: fixing glitches the original hardware had, adding online play, and giving split-screen players their own screen. Every enhancement is a **toggle**. The accurate version is always underneath, and the accuracy tests always run with every enhancement off.

Enhancements come in two tiers:

| Tier | What it changes | Examples | Rules |
|---|---|---|---|
| **1. View-only** | Only what you see or hear. The game itself runs exactly as on real hardware. | Own-view split-screen, removing sprite flicker at the drawing stage, higher 3D resolution, widescreen where it's purely visual | A test must prove the game's state stays byte-identical to an unmodified run (own-view already has this test). Allowed in netplay. |
| **2. Gameplay-affecting** | How the game runs. | Removing slowdown by overclocking, fixes that change timing or game memory | Always opt-in, off by default and clearly labeled. In netplay, only if every player turns it on, so rollback and desync checks stay correct. |

Own-view split-screen is the first tier 1 enhancement. It's already proven state-identical for GoldenEye, Perfect Dark and Super Mario Kart.

## The release rule

> Nothing is released until it is fully, completely done.

"Done" means: every test passes, every feature is in (including the clean-room BIOS and netplay), and real games run correctly. Until then, an emulator is a **beta** (version 0.x) if it's playable, or **in development** if it isn't playable yet.

The exact checklist for each emulator, and what's done today: **[ROADMAP-1.0.md](ROADMAP-1.0.md)**.

## Roadmap

**Next big milestone: one complete online game, end to end.** Before widening any claims, fROM0 will prove the whole idea on one game: Wave Race 64 on NUS0, two computers on different networks joining by room code, each racer in their own full-size view, for a full 20-minute session. GoldenEye 007 is next after it. The pass criteria:

- both direct and forced-relay connections are tested
- a simulated bad connection is tested: 80 ms ping, jitter, 1% packet loss
- full-state desync checks find no differences, and a deliberate difference *is* caught
- emulation speed and rollback headroom are measured with own-view on and off
- a new player gets a download and exact instructions

The console order Samuel set:

1. **PS2**: make it playable, then finish it.
2. **Game Boy Advance**: running now, alongside PS2.
3. Game Boy / Game Boy Color
4. Dreamcast
5. Sega Saturn
6. Sega CD
7. Sega Genesis
8. Master System / Game Gear

Meanwhile, the betas keep closing their last gaps (below), and netplay gets connected to each emulator.

## What is honestly not done yet

A project like this is only trustworthy if its gaps are public:

- **Clean-room redo (audit, 2026-12-09):** agents broke the from-scratch rule in a few places by reading or recalling other emulators' code. These parts are being rewritten by fresh agents, from hardware docs and black-box tests only: NUS0's graphics chip (RDP, was based on angrylion), Mode7's sound chip (DSP, was based on blargg's), GS2's disc drive, sound chip, controller/memory card port and memory cards (were based on PCSX2), and Mode3's bus/sound timing (was based on NanoBoyAdvance and GBAHawk, already removed). Reading other emulators' code is now a hard rule violation for every agent.
- **NES:** a full boot check of all 194 Famicom Disk System games is still running.
- **SNES:** four cartridge chips (S-DD1, SPC7110, OBC1, S-RTC: games like Star Ocean, Street Fighter Alpha 2, Far East of Eden Zero), own-view for Top Gear 3000, and netplay lobby wiring.
- **N64:** one CPU test (ExceptionCompareDisabled) waits on real-hardware RDRAM timing. No emulator passes it today. Speed work (full speed in every game) and netplay lobby wiring are also still to do.
- **PS2:** one ps2autotests test (the VU's EFU math) waits on measurements from a real PS2, and Samuel doesn't have one yet. GTA III hangs on its second loading screen (being fixed now). Four IOP parts (disc drive, sound chip, controller/memory card port, memory cards) are being rewritten from scratch, because an earlier agent read another emulator's code while writing them.
- **PS1:** three open bugs, all found while recording previews:
  - GTA 1 runs with sound but shows a black screen after the PlayStation logo.
  - The BIOS's interlaced screens flicker, showing every other field.
  - The CHD reader rejects a valid CHD that MAME's chdman verifies.
- **PS2:** not playable yet. GTA III reaches its intro, not gameplay, and it runs well below full speed.
- **GBA and everything after it:** in development or not started.

## Running them

**Prebuilt beta downloads:** Sprite0, Mode7, NUS0 and PSXP have ready-to-run Windows builds (no Rust or Node.js needed) on each repository's Releases page: [Sprite0](https://github.com/SamuelArther/Sprite0/releases), [Mode7](https://github.com/SamuelArther/mode7/releases), [NUS0](https://github.com/SamuelArther/nus0/releases), [PSXP](https://github.com/SamuelArther/psxp/releases). They're 0.x pre-releases (betas), built and unit-tested by GitHub Actions; the accuracy scores come from full local runs (see each repo's status.json).

To build from source, each repository's README has full steps. In general:

```bash
# Rust emulators (mode7, nus0, psxp, gs2, mode3)
cargo build --release
mode7 play "Super Mario World (USA).sfc"   # or just: mode7  (pick from your games folder)

# Sprite0 (NES)
npm install
node bin/sprite0.js
```

You supply your own games and, if you want the genuine BIOS, your own BIOS dump.

## Repositories

| | Repository | Status |
|---|---|---|
| Website + this mission | [fROM0](https://github.com/SamuelArther/fROM0) | live |
| NES / FDS | [Sprite0](https://github.com/SamuelArther/Sprite0) | beta |
| SNES | [mode7](https://github.com/SamuelArther/mode7) | beta |
| N64 | [nus0](https://github.com/SamuelArther/nus0) | beta |
| PS1 | [psxp](https://github.com/SamuelArther/psxp) | beta |
| PS2 | [gs2](https://github.com/SamuelArther/gs2) | in development |
| GBA | [mode3](https://github.com/SamuelArther/mode3) | in development |
| Game Boy / Color | [dmg0](https://github.com/SamuelArther/dmg0) | planned |
| Dreamcast | [pvr2](https://github.com/SamuelArther/pvr2) | planned |
| Saturn | [quad0](https://github.com/SamuelArther/quad0) | planned |
| Sega CD | [asic0](https://github.com/SamuelArther/asic0) | planned |
| Genesis | [va6](https://github.com/SamuelArther/va6) | planned |
| Master System / Game Gear | [psg0](https://github.com/SamuelArther/psg0) | planned |
| Netplay (shared) | [netplay](https://github.com/SamuelArther/netplay) | server live, client done |

The website is built by `build_site.py` in this repository and served by GitHub Pages.

## License

**GPL-3.0** (see [LICENSE](LICENSE)). You're free to use, study, share and change it. If you share a version built on it, it has to stay under the GPL with its full source code, and it has to keep the "© fROM0, Samuel Arther 2026" copyright. Nobody can turn it into a closed-source product or pass it off as their own. This covers the website and its generator. Each emulator's repository has its own LICENSE (also GPL-3.0).

---

© fROM0, Samuel Arther 2026
