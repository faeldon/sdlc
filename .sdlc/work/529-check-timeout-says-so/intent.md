---
id: 529
slug: check-timeout-says-so
tier: 2
impact: minor
stage: shipped
created: 2026-12-22
opened: 2026-12-22T08:52Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-22-18
depends_on:
serves: [O3, O6]
origin: self
closes: [528]
fixes: [2026-12-22-18]
---

# 529 — An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out

## Problem

Every acceptance check runs under one fixed limit, `CHECK_TIMEOUT = 300` in `scripts/sdlc.py`
(`cmd_accept()`, through `_communicate_whole()`), the same in every host repo, with no setting a
host can raise. A check that runs longer is stopped and recorded exactly as a check that found a
fault: its result has `exit: null` and `passed: false`, and the only trace of the limit is a last
output line, `timed out after 300s`. Everything downstream reads only the verdict:

- `factory.py accept` and `precheck` write `Verdict: FAIL` into the change's
  `build/land-accept.md`, the same line a failing check gets.
- A stacked train, reading that verdict through `_accept_state()` in
  `plugins/factory/scripts/landing.py`, ejects the change with "its acceptance checks failed on the
  change as rebased, in build/land-accept.md: ship it by hand". Nothing in the change was wrong,
  and shipping by hand wasn't needed.

Issue #528 reports it from use in a host repo whose checks build against a warehouse. One
legitimate check (a paid build of about 4.5 minutes, then a comparison against the deployed
tables) passed under the limit, then timed out an hour later as a stacked check, and the train
ejected the change. The only way past it today is to split the check, which works only when its
steps can be separated. It also edits `checks.md` after the landing's yes, so the next landing asks
again.

Bug 2026-12-22-18.

## Outcome

- A repo can set its own default limit for an acceptance check in `.sdlc/config.toml`, read from
  the base branch as the other close and landing keys are. With it unset, the limit is 300
  seconds, exactly as today.
- A single check can ask for a longer or shorter limit of its own in `checks.md`, beside its `sh`
  block, which `sdlc.py checks` and `accept` read and report.
- A check that runs out of time is recorded as timed out, never only as failed:
  - in `accept`'s JSON;
  - in `build/land-accept.md`'s attempt;
  - in `precheck`'s result;
  - in the train's reason for leaving the change out, whose way on says to rerun it or raise its
    limit, not to ship it by hand.
  A check that exits non-zero is still a failure, worded as today.
- Tests show that a check sleeping past a configured lower limit is recorded as timed out, that a
  check running past 300 seconds within a configured higher limit passes, and that the default
  stays 300 with no setting.
- **Moves O3:** a slow but sound check no longer costs the person a ship by hand, or a re-asked
  landing after splitting it.
- **Moves O6:** an unattended train tells a check that ran out of time from one that found a
  fault, so it never ejects a sound change with the wrong way on.

## Adds or removes

It adds a config key, an optional per-check line in `checks.md`, and a timed-out state beside pass
and fail. Removing the limit would not do instead: the limit is what stops a hung check from holding
ship or a train forever. Raising the fixed number would only move the line for the next host with a
slower check, and still read a timeout as a failure.

## Affected

- **Area:** acceptance checks (`sdlc.py checks` and `accept`), the factory's `accept`, `precheck`
  and the train's stacked checks, and the record they share.
- **Files & components:** `scripts/sdlc.py` (`CHECK_TIMEOUT`, `cmd_accept()`, the `checks.md`
  reader, `load_config()` and `CONFIG_KEYS`), `plugins/factory/scripts/factory.py` (`accept`,
  `_write_accept()`, `read_gate_file()`), `plugins/factory/scripts/landing.py` (`_accept_state()`,
  `cmd_precheck()`, the stacked-check refusal), `plugins/factory/scripts/train.py` (the eject
  reason), `templates/checks.md` if it names the new line, `docs/REFERENCE.md`, and the factory
  README.
- **Downstream:**
  - every host's acceptance checks, which must run exactly as today while the key is unset;
  - `build/land-accept.md`, read by the landing, the board, `status` and close's metrics through
    copies pinned by tests;
  - the train's reasons, shown to the person and on the board.
- **Contracts:**
  - `land-accept.md`'s verdict line, a file the plugin writes, which existing readers parse;
  - the copies of the record's parsing that `factory.py` and `sdlc.py` each keep, pinned by tests;
  - `READS_CONFIG` and the skills that read the new key;
  - `[review] sensitive` paths `landing.py` and `train.py`;
  - and the rule that `TEMPLATE_READS` gets an entry when the script reads a new line of a
    template.

## Constraints

- With the key unset and no per-check line, every check runs, passes and fails exactly as today,
  and its record reads the same to every existing reader.
- A hung check still stops: the limit can be raised, never turned off.
- A timed-out check is never a pass: the landing still won't commit a change whose checks didn't
  pass on it as it stands.
- The per-check limit is read from the `checks.md` the landing's yes covered, so changing it after
  the yes is a changed `checks.md`, as today.

## Open questions

- ~~Is a timed-out check its own verdict word in `land-accept.md` (`Verdict: TIMEOUT`), or a `FAIL`
  with a second line saying why, so readers that know only `PASS` and `FAIL` keep working?~~
  Resolved: `Verdict: FAIL` with a `Timed out: <name> (<n>s)` line, which both readers read alike
  (spec R8, R9).
- ~~Should the limit have a ceiling, so a typo can't hold a train's run lock for hours?~~ Resolved:
  yes, 1800 seconds, the gate's and the deploy's limit (spec R1, R5).
- ~~After a stacked check times out, should the train still leave the change out, as any failed
  check is, with a new way on? Or should it stop for the person, as a red build stops it?~~
  Resolved: the loop already pauses before leaving it out; its way on puts a rerun of
  `factory.py accept <NNN>` first, and a passing rerun lands it with no ejection (spec R11, R12).
- ~~Does the hand-run `/sdlc:ship` need to say anything new when its own `accept` times out, beyond
  what `accept` prints?~~ Resolved: yes, ship's Step 1 names a timeout and its two ways on (spec
  R18).
