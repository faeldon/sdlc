---
id: 529
slug: check-timeout-says-so
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 529 — An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

**The limit**

- **R1.** `[checks] timeout` is a config key: whole seconds from 1 to 1800, default 300. A value
  that isn't one (`0`, `1801`, `true`, `"600"`) is a warning naming the key and the range, and the
  limit stays 300. Test: `tests/test_config_resolution.py`, one case per bad value, one good value
  and the default.
- **R2.** `accept` takes the default limit from the base branch's committed config, never the
  change's own. Test: `tests/test_acceptance.py`. With `timeout = 1` on the base and `timeout = 5`
  on the change's branch, `sleep 3` times out. With the two swapped, `sleep 2` passes.
- **R3.** With no key, no base branch, or a base config that won't parse, every check runs under
  300 seconds. Test: `tests/test_acceptance.py`, a stand-in for `_communicate_whole()` that records
  the limit it is given.
- **R4.** One `Timeout: <seconds>` line in a check's section, outside any fence, sets that check's
  own limit, over the repo's default and in either direction. Test: `tests/test_acceptance.py`. With
  the base at 1, a check with `Timeout: 5` sleeping 2 passes; with the base at 5, a check with
  `Timeout: 1` sleeping 3 times out. With the base at 900, the stand-in sees 900 and the check
  passes. A `Timeout:` line inside a fence changes nothing.
- **R5.** A `Timeout:` line that isn't a whole number from 1 to 1800, or a second one in the same
  section, is a problem in `checks.md` that names the section and the range. `checks` and `accept`
  exit 1 on it and `vet --strict` reports it. Test: `tests/test_acceptance.py`, new cases of
  `test_checks_problem` and one through `vet`.
- **R6.** `checks`, `accept` and `preflight`'s `checks` part give each check's `timeout`, the seconds
  that apply to it, and `timeout_set`, true when its own line set it. Test:
  `tests/test_acceptance.py`.

**What a timeout is recorded as**

- **R7.** In `accept`'s JSON a check stopped at its limit has `timed_out: true`, with `exit: null`
  and `passed: false` as today. Every other result has `timed_out: false`, a check that couldn't
  start included. The top-level `timed_out` is true only when the run didn't pass, `checks.md` has
  no problem, and every check that didn't pass timed out. Test: `tests/test_acceptance.py`: a
  timeout alone, a timeout beside an `exit 3`, an `exit 3` alone, a check that prints
  `timed out after 300s` and exits 1, and a stand-in raising `OSError`.
- **R8.** `factory.py accept` and `precheck` record such a run in `build/land-accept.md` as
  `Verdict: FAIL` with a `Timed out: <name> (<n>s)` line in the attempt's header, and that check's
  line reads `timed out after <n>s` in place of `exit None, failed`. Both return `timed_out: true`,
  and `precheck` still exits 0. A run with any real failure has no `Timed out:` header line. Test:
  `tests/test_land.py`, through each command.
- **R9.** `read_gate_file()` and `run_records.read_gate_attempts()` both give an attempt's
  `timed_out`, that line's text or None, and read it alike. A `Timed out:` line in a check's indented
  output is never read as the record's. Test: `tests/test_modules.py`, the key added to
  `test_both_gate_readers_read_the_command_and_tail_alike` with a new record.
- **R10.** A record with no timeout is byte for byte what it is today. Test: `tests/test_land.py`,
  the whole text of a passing and a failing attempt.

**The landing**

- **R11.** When the stacked checks only timed out, the train's reason says they ran out of time,
  names each check and its limit and `build/land-accept.md`, and says to run them again or raise the
  limit. It never says `ship it by hand` or `failed`. A real failure keeps today's sentence word for
  word. Test: `tests/test_train.py`, a two-change train whose second change's check passes alone and
  sleeps past its limit once stacked, beside
  `test_failing_acceptance_checks_as_stacked_eject_only_that_change`, unedited.
- **R12.** The loop stops at that reading with cause `review`, ejecting nothing itself, and its way
  on names `factory.py accept <NNN>` first, then leaving the change out. If that rerun passes, the
  next reading goes on with the change and it lands with no ejection. If the person reruns the
  landing instead, the change is left out as today. Test: `tests/test_train.py`, both ways on.
- **R13.** Autopilot never reruns a timed-out check. A change whose own `accept` timed out is held
  with `its acceptance checks timed out`, and one that failed keeps today's words. Test:
  `tests/test_autopilot.py`.
- **R14.** `factory.py` never cuts off an `accept` whose checks are all within their limits. The
  outer limit on that call is the larger of `SDLC_TIMEOUT` and the sum of the checks' limits plus
  600 seconds, and stays `SDLC_TIMEOUT` when the checks can't be read. Test: `tests/test_land.py`,
  the limit passed for three checks at 1800, for one at 300, and for an unread file.
- **R15.** A `Timeout:` line added, changed or removed since the landing's yes makes that check an
  edited one: it runs unattended only if its command is on the read-only list and the approver clears
  it, and the approver is told the limit. A train state written before this change reads as having
  no limits of its own. Test: `tests/test_train.py`, on `checks_clearance()` and the `land-checks`
  prompt.
- **R16.** The landing question shows `(limit <n>s)` beside a check that sets its own limit, and is
  unchanged for one that doesn't. Test: `tests/test_land.py`.

**The words around it**

- **R17.** `docs/REFERENCE.md` documents the key, the line, the range and the base-branch reading,
  and no longer says a check has a fixed 300 seconds. `templates/checks.md` and the copy of its note
  in `plugins/factory/agents/builder.md` name the optional line. Check: `checks.md` section *The
  limit is documented*.
- **R18.** `/sdlc:ship` Step 1 shows a check's limit when it sets its own, and reports a timed-out
  check as timed out, with the two ways on. The land skill's `resume.md`, the build skill's
  `precheck` step and report, and the factory README say what a timeout is. Check: `checks.md`
  section *The skills name a timeout*. `checks.timeout` joins ship's list in `READS_CONFIG`, which
  `tests/test_skills.py` enforces.
- **R19.** `.sdlc/setup.json` matches what ships. Check: the gate, which fails while `sdlc.py drift`
  reports anything here.

## Design

### Checked in the code

- `cmd_accept()` in `scripts/sdlc.py` is the only place a check runs. The factory reaches it through
  `_accept_attempt()`, which `accept` and `precheck` share.
- A stacked failure doesn't eject the change at once. `land_verdict()` returns `stop`, the train
  reads it as `eject` with cause `review`, and the loop pauses there, since `RUN_EJECTS` holds
  `gate` alone. The change is left out when the person reruns the landing. The wrong part today is
  the reason and the way on, not the pause.
- `_accept_state()` reads the last attempt on the build as it stands. A passing rerun during the
  pause therefore already moves the train on. Nothing tells the person so.
- `_sdlc()` runs every `sdlc.py` call under `SDLC_TIMEOUT`, one hour. Raised limits could pass it,
  and the whole `accept` would then be cut off as "couldn't run", with no attempt recorded. R14
  closes that.

### The limit

`CONFIG_KEYS` gains `"checks": {"timeout": 300}`. `timeout` joins `INT_KEYS` with a least value of
1, and a new `INT_MAX` table beside `INT_MIN` holds its ceiling, 1800. `_apply_config()` checks both
bounds. Keys without a ceiling keep today's warning text.

A helper beside `acceptance()` reads the default with
`_config_at(main_root(root), "refs/heads/<base>")`, as `cmd_gate()` reads its command, and falls
back to the shipped default. An uncommitted edit to the main checkout's config therefore has no
effect until it is committed, as with the close keys.

`acceptance()` reads the `Timeout:` line while it walks each section outside fences. It stays a pure
reader of the file: `_checks_report()` and `cmd_accept()` fill in the default. The existing tests
that stub `CHECK_TIMEOUT` set the base's key instead.

### The timed-out state

`cmd_accept()` sets `timed_out` in its `TimeoutExpired` branch, never by matching output. A check
that also left files behind is still timed out, and `left` lists them as today. The last output line,
`timed out after <n>s`, stays, with the limit that applied.

The record keeps `Verdict: FAIL` and gains a second line:

```text
ACCEPT: FAIL

## Attempt 2

Verdict: FAIL
Build: 4f0c2d9e8b7a6153
By: train
Timed out: The built tables match (300s)

- The built tables match: timed out after 300s
    …
```

`run_records.py` holds the line's one pattern, and both readers use it. Every reader that knows only
`PASS` and `FAIL` still reads a change whose checks haven't passed.

### The landing

`land_verdict()` words the problem from the attempt's `timed_out` and returns it. The train passes
it on with its `eject` step only when it is the round's sole problem, and `_run_plan()` then puts
the rerun first in the way on. The reason stays true after the change is left out: landing it again
runs the checks again. The cause stays `review`, so the ejection's record and the retrospective's
counts don't change.

`_checks_now()` carries `timeout` only for a check that set its own. A moved repo default therefore
never makes an unchanged check look edited, and existing train state keeps its shape.

## Contracts touched

- **Mechanism vs. policy.** The limit is the host's, read through `CONFIG_KEYS` and
  `_apply_config()` alone. Additive, with today's default.
- **What a file the plugin writes means.** `build/land-accept.md` gains a line. No existing line
  changes meaning, and a record with no timeout is unchanged (R10).
- **One reader of a run's records.** The pattern lives in `run_records.py`. `read_gate_file()`, a
  listed copy, uses it and is pinned (R9).
- **`accept` is never pre-approved.** Unchanged. No rule is added, and the way on names the command
  for the person, behind the harness's prompt.
- **The landing's yes covers the checks as written.** R15 keeps a changed limit a changed check.
- **Sensitive paths.** `landing.py`, `train.py` and `autopilot.py` change, so ship's deep review
  applies.
- **Irreversible path.** `templates/checks.md` changes. A host's own override keeps working, since
  the line is optional. Recovery is a corrected note in the next release.
- **`TEMPLATE_READS`.** No entry. It lists what an override must hold or be misread, and an
  override without this line isn't. An entry would report every such override as breaking.
- **`READS_CONFIG`, Windows, the shipped docs' shape.** Ship's list gains the key. The new tests in
  `tests/test_acceptance.py` stay `portable`. The template's line goes in its note, adding no prompt.

No invariant needs to change.

One compatibility note: an open change whose `checks.md` already has a prose line starting
`Timeout:` would have it read as a limit, or reported as a problem.

**Boundaries**

- Always: stop a check at its limit, end its whole process group, and record the timeout as one.
- Ask first: rerun a timed-out check in a train, or leave its change out.
- Never: turn the limit off, count a timeout as a pass, or take the default from the change's own
  branch.

## Alternatives rejected

- **`Verdict: TIMEOUT`.** Both readers match only `PASS` and `FAIL`, so an older copy would see no
  verdict. The train would name `accept` again and stop with "the step didn't take".
- **Removing the limit.** It is what stops a hung check from holding ship or a train.
- **Raising the fixed number.** It moves the line for the next slower host and still reads a timeout
  as a failure.
- **`[commands] check_timeout`.** `commands.check` is the gate, so the name would read as the gate's
  limit.
- **The train reruns a timed-out check itself.** A check can be a paid build, and a hung one would
  hold the run lock twice as long.
- **Stopping the whole train, as a red build does.** The build belongs to the whole stack. A check
  belongs to one change, and the others can still land.
- **A new ejection cause, `timeout`.** It would change what the retrospective counts, for a
  difference the reason already states.
- **No outer limit on the factory's `accept` call.** Simpler than R14, but it drops the only stop on
  a hang outside a check, such as `uv` or git.
- **Adding the key to the landing's `commands` signal.** That signal covers what a close runs. This
  key is read only once it is on the base, and is bounded.

## Verification

Run by the gate, or with no person present:

- `./check.sh` exits 0.
- `uv run --group dev pytest -q tests/test_acceptance.py tests/test_config_resolution.py tests/test_modules.py tests/test_land.py tests/test_train.py tests/test_autopilot.py -n auto --dist worksteal`
  passes.
- `uv run --quiet --script scripts/sdlc.py drift` reports nothing, after `sdlc.py record` from the
  change's checkout.
- `sdlc.py accept <NNN>` passes this change's two `checks.md` sections, each a grep for a short
  token in the files R17 and R18 name.

The person's, and no requirement's check:

- In a scratch repo with `timeout = 400` committed on the base, a check of `sleep 310` passes. The
  suite proves this with short sleeps and a recorded limit, never a five-minute wait.
- The skills' cases for `ship`, if ship's preflight puts them in scope. They are paid.

