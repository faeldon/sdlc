---
id: 466
slug: gate-scratch-folder
tier: 1
impact: none
stage: shipped
created: 2026-12-19
opened: 2026-12-19T11:57Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-25
depends_on:
serves: none
origin: self
---

# 466 — The gate's test runs can put their temp files in a scratch folder the machine names

## Problem

**One run of this repo's suite writes about 350,000 temp files, and with several gates at once
that flood stalled the machine (2026-12-19-25).** `./check.sh` runs pytest with nothing said
about where its temp files go, so `tmp_path` and `tmp_path_factory` land in the system temp folder
(`$TMPDIR/pytest-of-<user>/pytest-N`). Most of a test's files are the scratch git repos its
fixtures build: the last full run left 351,764 entries there, and the `pytest-N` numbering had
reached about 2,570 runs on this machine. Each gate creates and then deletes all of them, and the
factory runs a gate per round per change plus one at each landing, often in four worktrees at
once.

On macOS every one of those events goes through `fseventsd`, which logs each change on the volume.
On 2026-12-19 it had grown to 8 GB resident at 140% CPU, the kernel reported memory pressure at
level 2 for minutes, and every factory step's command waited its 300 seconds and exited 75: all
five of 463's round-1 reviewers that ran commands came back `UNRUN`, and 465's builder spent about
40 of its first 60 minutes waiting for room. Restarting `fseventsd` (`sudo killall fseventsd`)
freed it at once; it had happened before. Other platforms pay differently for the same churn: a
Linux `/tmp` on tmpfs (the default on some distributions) holds the suite's 2 GB in RAM, and on
Windows Defender scans each file as it is created.

Nothing lets a machine move the churn somewhere it costs nothing: a fixed `--basetemp` won't do,
since pytest wipes it at each run's start and gates run side by side in several worktrees.

## Outcome

- `check.sh` reads an optional `SDLC_SCRATCH`. When it is set to an existing folder, the suite's
  temp files go under it (pytest's own numbered `pytest-of-<user>/pytest-N` folders, so gates
  running side by side never share or wipe one another's); when it is unset or empty, `check.sh`
  behaves exactly as today, so CI, a contributor's clone and a host see no change.
- When `SDLC_SCRATCH` is set but isn't a writable folder, `check.sh` refuses before any step runs,
  naming the variable and the path, rather than running the suite somewhere else unseen.
- It reaches every gate that runs `check.sh`, the factory's (`gate`, `check`, the landing's) and
  `sdlc.py gate` included, by the environment they already pass through (`host_env()`,
  `child_env()`), with no change to either script.
- `docs/CONTRIBUTING.md`'s *The gate* says what `SDLC_SCRATCH` is for and how to set one up on
  each platform: on macOS an APFS volume with an empty `.fseventsd/no_log` at its root and
  Spotlight off for it (`mdutil -i off`); on Linux a disk-backed folder rather than a tmpfs
  `/tmp`; on Windows a Dev Drive. It says the variable is this repo's own, never a host's.
- Tests prove it: with `SDLC_SCRATCH` set, a run of `check.sh`'s pytest step puts its temp folder
  under it; unset, it doesn't; set to a missing path, `check.sh` exits non-zero before ruff runs.

## Adds or removes

Adds one optional environment variable to this repo's own gate script and a section of
CONTRIBUTING.md. Nothing underneath does it instead: pytest's `--basetemp` is wiped per run and
can't be shared by gates running at once, and `TMPDIR` set for the whole session would move every
program's temp files, not only the suite's.

## Affected

- **Area:** this repo's gate, `./check.sh`, and its contributor docs. Nothing a host runs.
- **Files & components:** `check.sh`, `docs/CONTRIBUTING.md` (*The gate*), a test of `check.sh`'s
  scratch handling (beside the tests that already read `check.sh`).
- **Downstream:** every gate in this repo, by hand and the factory's; CI, unchanged while the
  variable is unset.
- **Contracts:** `check.sh` stays fail-fast and refuses arguments other than `--round`; the
  factory's gate passes the host's environment through (`host_env()`, `child_env()`); the scripts
  run on Windows, where CI's Windows job runs only `portable` tests.

## Constraints

- Unset or empty `SDLC_SCRATCH` changes nothing, byte for byte in what the suite does.
- No fixed `--basetemp`: concurrent gates must never wipe one another's folders.
- Naming no machine's layout: the docs use placeholders (`/Volumes/Scratch`, `<path>`), never a
  home directory.

## Approach

In `check.sh`, after the argument check and before ruff: when `${SDLC_SCRATCH:-}` is non-empty,
refuse (exit 2, one line to stderr naming the variable and path) unless it is a directory that can
be written, then `export TMPDIR="$SDLC_SCRATCH"` for the rest of the script, so pytest's
`tmp_path_factory` makes its numbered folders there (`tempfile.gettempdir()` reads `TMPDIR`). With
it unset, nothing is exported. A test runs `check.sh`'s scratch block the way the existing tests
read `check.sh`, or runs pytest's temp-path logic under the exported `TMPDIR`, and checks the three
cases in the Outcome without running the whole suite. CONTRIBUTING.md's *The gate* gains one
short section with each platform's setup, written with placeholders.

## Open questions

- Should the refusal for a bad `SDLC_SCRATCH` be exit 2, as the argument refusal is, or 1?
- Does the test run a stub `check.sh` (its scratch block alone), or `check.sh` with ruff and
  pytest stubbed on `PATH`?
