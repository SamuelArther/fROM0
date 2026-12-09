# What "1.0" means: the checklist for each emulator

fROM0's [release rule](README.md#the-release-rule) says nothing is called released until it's
fully, completely done. This file spells out exactly what "done" means for each emulator, so
anyone can see what's finished and what isn't.

**Snapshot: 2026-12-09.** Taken from each repository's README, test files and `status.json`, and
the agents' work notes. Something only counts as ✅ once it's on the repository's `main` branch.
Work that's written but not pushed yet counts as 🟡.

| Mark | Meaning |
|---|---|
| ✅ | done |
| 🟡 | partly done (the note says what's missing) |
| ⬜ | not started |
| — | doesn't apply to this console (the note says why) |

## The list every emulator has to meet

1. **Every test suite passes at 100%**, timing tests included. A test may only be skipped with
   written proof, next to the skip, that the test disagrees with real hardware.
2. **A clean-room BIOS** (or boot ROM) built in, if the console has one, with a `CLEANROOM.md`
   record. The genuine BIOS stays the default when you have your own.
3. **Save states**, and save states from older versions keep loading.
4. **Netplay:** the shared lobby (room codes) and rollback wired into the emulator, and tested
   with a real online game between two houses.
5. **Own-view** for the console's split-screen games, each one proven to leave the game's state
   byte-identical to an unmodified run.
6. **Display:** 4:3 like a TV by default, native square pixels as an option, a key to flip
   between them while playing, and no smoothing or filters.
7. **BIOS import keeps a copy:** a BIOS given from anywhere is checked and copied into the
   emulator's own folder, so it keeps working after the original is deleted.
8. **Controllers:** Xbox-style pads, plus the console's special controllers that games need.
9. **A prebuilt download**, so people can run it without building it themselves.
10. **Runs a broad sample of the library correctly**, checked by a repeatable run over many games
    with the results written down. Every game counts; no game is the goal on its own.

---

## Sprite0 (NES + Famicom Disk System): beta

**Test suites**

| Item | Status | Notes |
|---|---|---|
| nestest | ✅ | matches the log line for line |
| Tom Harte CPU tests | ✅ | 2,560,000 / 2,560,000 |
| Test ROM suite (blargg and others) | 🟡 | 144 / 144 self-checking tests pass; 12 more only draw a picture and aren't compared automatically yet |
| AccuracyCoin | ✅ | 147 / 147 |
| Mapper checks | ✅ | 226 / 226 |
| Expansion audio levels vs real hardware | ✅ | 8 / 8 |
| Famicom Disk System | ✅ | 30 / 30 |
| Sprite0's own FDS BIOS | ✅ | 107 / 107 |
| NTSC / PAL / Dendy timing | ✅ | 28 / 28 |
| Zapper, light gun, rewind, fast-forward | ✅ | 14 / 14 and 18 / 18 |
| Cartridge boards (mappers) | 🟡 | 64 mapper numbers, covering nearly every licensed game; rarer and unlicensed boards still missing |

**Features**

| Item | Status | Notes |
|---|---|---|
| Clean-room BIOS | ✅ | own FDS BIOS with [CLEANROOM.md](https://github.com/SamuelArther/Sprite0/blob/main/CLEANROOM.md) (the NES itself has no BIOS). One routine (UploadObject) is close to Nintendo's timing but not cycle-exact |
| Save states | ✅ | F5 / F9; old states keep loading |
| Netplay lobby wired in | ⬜ | |
| Own-view | ⬜ | first: find which NES games have split-screen at all |
| 4:3 / native | ✅ | F3 flips it |
| BIOS import keeps a copy | ⬜ | the FDS BIOS dump has to be put in `~/.sprite0/bios/` by hand |
| Controllers | 🟡 | Xbox pads and the Zapper work; other special controllers not checked |
| Prebuilt download | 🟡 | release workflow in place; nothing published yet |
| Broad library sample | 🟡 | 57 Disk System games compared on both BIOSes so far; no repeatable run over the cartridge library yet |

## Mode7 (Super Nintendo): beta

**Test suites**

| Item | Status | Notes |
|---|---|---|
| 65816 CPU SingleStepTests | ✅ | 5,080,400 / 5,080,400 (cases where real chips differ are excluded, with proof) |
| SPC700 SingleStepTests | ✅ | 256,000 / 256,000 |
| PeterLemon test ROMs (pictures) | 🟡 | 142 pass, 0 fail, 12 proven skips; 10 music demos have nothing to compare against yet |
| undisbeliever's tests | ✅ | all 108 start and draw; timing tests 3 / 3 |
| blargg SPC and timer tests, gilyon cputest/spctest, byuu's DMA/HDMA timing tests, Sour's dma_irq_test | ✅ | |
| Cartridge chip tests (Cx4, ST010/011, ST018) | ✅ | cx4test 7 / 7; ST01x self-tests and checksums right |
| Remaining cartridge chips: S-DD1, SPC7110, OBC1, S-RTC | ⬜ | |

**Features**

| Item | Status | Notes |
|---|---|---|
| Clean-room SPC700 boot ROM | ✅ | rewritten 2026-12-09 by a fresh agent from a behavior-only spec, with [CLEANROOM.md](https://github.com/SamuelArther/mode7/blob/main/CLEANROOM.md) |
| Save states | ✅ | plus rewind and fast-forward |
| Netplay lobby wired in | ⬜ | |
| Own-view | 🟡 | done and proven for 2 split-screen games (Super Mario Kart, Top Gear 3000); the rest of the library not surveyed |
| 4:3 / native | ✅ | F3 flips it |
| BIOS / firmware import keeps a copy | ⬜ | the boot ROM and the cartridge chips' firmware are only read from `~/.mode7/firmware/` |
| Controllers | 🟡 | Xbox pads for 2 players; the core has slots for 4 controllers (multitap), not checked end to end yet; mouse and Super Scope not done |
| Prebuilt download | 🟡 | release workflow in place; nothing published yet |
| Broad library sample | 🟡 | a handful of game smoke tests; no repeatable run over the library yet |

## NUS0 (Nintendo 64): beta

**Test suites**

| Item | Status | Notes |
|---|---|---|
| n64-systemtest | ✅ | 4637 / 4637 |
| n64-systemtest, timing build | ✅ | base 4637 / 4637, timing 1604 / 1604, cycle 13 / 13 |
| Dillon's n64-tests | ✅ | 26 / 26 |
| PeterLemon CPU tests | 🟡 | 111 / 112; the last needs RDRAM timing that has never been published (to be measured on a real N64) |
| PeterLemon RDP tests | ✅ | 124 / 129 pixel-exact, 5 proven skips |
| PeterLemon RSP tests and r64emu's RSP vectors | ✅ | |

**Features**

| Item | Status | Notes |
|---|---|---|
| Clean-room boot | ✅ | built-in boot, no PIF ROM needed, with [CLEANROOM.md](https://github.com/SamuelArther/nus0/blob/main/CLEANROOM.md) |
| Save states | ✅ | round-trip bit-exact |
| Netplay lobby wired in | ⬜ | the first complete online game is the next milestone |
| Own-view | 🟡 | done and proven for 2 split-screen games (GoldenEye 007, Perfect Dark, 2-4 players); the rest of the library not surveyed |
| 4:3 / native | ✅ | |
| BIOS import keeps a copy | 🟡 | written, not on `main` yet |
| Controllers | ✅ | Xbox pads, USB N64 controller adapters, Controller Pak, Rumble Pak |
| Full speed on an ordinary PC | 🟡 | not every game runs at full speed yet |
| Prebuilt download | 🟡 | release workflow in place; nothing published yet |
| Broad library sample | 🟡 | sound checks and own-view tests on a few games; no repeatable run over the library yet |

## PSXP (PlayStation): beta

**Test suites**

| Item | Status | Notes |
|---|---|---|
| ps1-tests (vs captures from a real PS1) | ✅ | 34 / 34 on Sony's BIOS and 34 / 34 on ours |
| ps1-tests left out | 🟡 | `timer-dump` needs a modified console; `gpu/benchmark` and the interactive tools have no real-console capture to compare with |
| Peter Lemon CPU/GTE | ✅ | 31 / 31 on both BIOSes |
| amidog psxtest_cpu + psxtest_cpx | ✅ | 2 / 2 on both BIOSes |
| amidog psxtest_gte | 🟡 | passing on both BIOSes in work that's not on `main` yet |
| Unit tests | ✅ | 82 / 82 |

**Features**

| Item | Status | Notes |
|---|---|---|
| Clean-room BIOS | ✅ | own 512 KB BIOS with Samuel's boot screen, with [CLEANROOM.md](https://github.com/SamuelArther/psxp/blob/main/CLEANROOM.md) |
| Save states | ✅ | old states keep loading |
| Netplay lobby wired in | ⬜ | |
| Own-view | ⬜ | |
| 4:3 / native | ✅ | F7 flips it |
| BIOS import keeps a copy | 🟡 | written, not on `main` yet |
| Controllers | 🟡 | Xbox pads, DualShock analog mode; multitap, light guns and mouse not done |
| Prebuilt download | 🟡 | release workflow in place; nothing published yet |
| Broad library sample | 🟡 | a few games checked, with open bugs listed [in the main README](README.md#what-is-honestly-not-done-yet); no repeatable run over the library yet |

## GS2 (PlayStation 2): in development

**Test suites**

| Item | Status | Notes |
|---|---|---|
| ps2autotests | 🟡 | 77 / 78; the last one (the VU's EFU unit) needs measurements from a real PS2. The test program is ready, but Samuel doesn't own a PS2 yet, so it waits until he does |
| Unit tests | ✅ | 247 / 247 |
| Further PS2 test suites (GS, VU, IPU, timing) | ⬜ | to be picked and added |

**Features**

| Item | Status | Notes |
|---|---|---|
| Clean-room BIOS | ⬜ | needs your own PS2 BIOS today |
| Save states | ⬜ | |
| Netplay lobby wired in | ⬜ | |
| Own-view | ⬜ | |
| Window, 4:3 / native | ⬜ | runs in the terminal only so far |
| BIOS import keeps a copy | 🟡 | written, not on `main` yet |
| Controllers | ⬜ | a DualShock 2 is emulated, but there's no window to play in yet |
| Prebuilt download | 🟡 | release workflow in place; nothing published yet |
| Broad library sample | ⬜ | not playable yet |

## Mode3 (Game Boy Advance): in development

**Test suites**

| Item | Status | Notes |
|---|---|---|
| jsmolka gba-tests, FuzzARM, ARMWrestler | ✅ | 16 / 16 |
| mGBA test suite | ⬜ | scores removed 2026-12-09: the timing code behind them was written after reading other emulators' source, so it was taken out and is being redone from scratch ([details](https://github.com/SamuelArther/mode3#a-note-on-honesty-2026-12-09)) |
| Hades tests | ⬜ | to re-run after the clean timing rewrite |
| AGS, NanoBoyAdvance hw-tests, alyosha's TAS tests, PeterLemon | ⬜ | next |

**Features**

| Item | Status | Notes |
|---|---|---|
| Clean-room BIOS | 🟡 | being written |
| Save states | 🟡 | in the core on `main`; the keys to use them come with the frontend, not on `main` yet |
| Netplay (link cable over the internet) | ⬜ | |
| Own-view | — | every GBA player already has their own screen |
| Display: native 3:2, sharp pixels | 🟡 | frontend written, not on `main` yet |
| BIOS import keeps a copy | 🟡 | written, not on `main` yet |
| Controllers | 🟡 | frontend written, not on `main` yet |
| Prebuilt download | 🟡 | release workflow in place; nothing published yet |
| Broad library sample | ⬜ | |

## The planned emulators (DMG0, PVR2, Quad0, ASIC0, VA6, PSG0)

None of these are started yet. Each one gets its own copy of this list when work begins:

| Item | Status |
|---|---|
| Pick the console's community test suites and list them here | ⬜ |
| Every suite passes at 100% (or proven skips) | ⬜ |
| Clean-room BIOS / boot ROM (if the console has one), with CLEANROOM.md | ⬜ |
| Save states | ⬜ |
| Netplay lobby wired in | ⬜ |
| Own-view for split-screen games (if the console has them) | ⬜ |
| 4:3 / native display (or the handheld's own shape) | ⬜ |
| BIOS import keeps a copy | ⬜ |
| Controllers, including special ones games need | ⬜ |
| Prebuilt download | ⬜ |
| Broad library sample | ⬜ |

---

© fROM0, Samuel Arther 2026
