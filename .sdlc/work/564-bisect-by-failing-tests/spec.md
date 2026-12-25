---
id: 564
slug: bisect-by-failing-tests
kind: spec
created: 2026-12-25
updated: 2026-12-25
---

# 564 — A red train tip is bisected by the tests that failed there · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code. A train's gate verdicts are the attempts `_read_gates()` reads from each live change's vouched `build/land-<n>.gate.md`, on that change's stacked commit, kept in `state["gates"]` with their `scope`. `_named_gate()` treats the highest PASS prefix as green and the lowest red above it as red, and ejects when they are next to each other. A gate at a prefix below the tip is only ever a bisect step. `gate --land` works out for itself what it runs: `land_rest_for()` does this for `land_rest`, and `_gate_step()` calls it. Every host command goes through `_run_check()`. Commands are read from the base branch by `_base_command()`.

R1. `[commands] bisect_check` is a config key that `sdlc.py config` shows, `null` by default (`CONFIG_KEYS`). A test in `tests/test_sdlc.py` fails if the key is missing or has a default other than null.

R2. The factory reads `bisect_check` from the base branch only (`_base_command(…, "bisect_check")`). A test in `tests/test_train.py` sets it only in a change's own checkout and fails if any prefix runs it.

R3. A gate at a bisected prefix runs `bisect_check` in `check`'s place when the base branch names both and all of these hold:
- the train's tip has a red attempt that isn't a bisect;
- the prefix is below the tip;
- the reuse rules don't settle the prefix (`reusable_gate()`, `land_rest_for()`);
- the tip change's worktree still holds the red record.

Under those conditions:
- `_train_gate()`'s step names the command under `bisect`, as it names `rest`.
- `gate <NNN> --land` runs it through `_run_check()`, with `BISECT_ENV`: `SDLC_RED_GATE`, the absolute path of the tip's red record, and `SDLC_RED_ATTEMPT`, the red attempt's number.
- The attempt is recorded with `Scope: bisect` and `Bisects: <change>/build/land-<n>.gate.md attempt <k>`, a path relative to the change folders that never names a machine path.
- `gate`'s output says `scope: bisect`.

A test in `tests/test_train.py` uses a stand-in command that writes out its environment. It fails if the command isn't run, if either variable is wrong, or if either line is missing or names an absolute path.

R4. Otherwise every gate runs as today:
- the base branch doesn't set `bisect_check`;
- the gate is at the tip, including a new tip after an ejection;
- the tip has no red attempt;
- a prefix the reuse rules settle (they come first);
- no `[commands] check` is set, in which case nothing gates.

Tests in `tests/test_train.py` fail if a train without the key runs anything but `check` at a prefix, or if a tip is ever gated by `bisect_check`.

R5. `child_env()` strips `BISECT_ENV` along with `ROUND_ENV`, so only a bisect gate is ever given those variables. A test in `tests/test_machine.py` (or wherever `ROUND_ENV`'s stripping is tested) fails if a child inherits them.

R6. `run_records.SCOPE_RE` reads `Scope: bisect`, so a bisect attempt is never read as `full`, by `read_gate_file()` or by `read_gate_attempts()`. `read_gate_file()` reads `Bisects:` into the attempt (`bisects`, None if absent), and `_read_gates()` copies it into the gate entry. A test fails if a bisect attempt reads as `full` or loses its `Bisects:`.

R7. In `_named_gate()`, a bisect-scope verdict counts only at a prefix below the tip, and only while its `bisects` names the tip's current red attempt. That attempt is the newest gate at the tip that isn't a bisect, and it must be a FAIL. Two tests in `tests/test_train.py`:
- (a) The last change is at fault and is ejected, and the new tip's stacked commit already has a bisect PASS. The test fails unless the next step is `gate` at the tip, run by `check`.
- (b) After an ejection, the new tip is red again. The test fails if an earlier bisect PASS, bound to the old red, is read as green rather than the prefix being bisected again.

R8. A bisect red at prefix `p`, with prefix `p−1` green, ejects `live[p−1]`. The ejection doesn't wait for a full gate on prefix `p` first, and the ejection's reason says the gate was `bisect_check`. A test in `tests/test_train.py` fails if a bisect red doesn't eject the change at fault, or if the reason doesn't name `bisect_check`.

R9. No reader that takes a train's gate PASS as covering a change counts a bisect-scope PASS:
- `landing.land_gate_verdict()`'s train cover;
- `landing.gate_kind()`, through `train._train_took_part()`, so `Sdlc-Landed`'s `gate=` never comes from a bisect pass;
- `train.train_record()`'s `TIP GATE:` line.

There is one test per reader in `tests/test_land.py` or `tests/test_train.py`. Each puts a bisect PASS on the change's stacked commit and fails if the reader reports PASS, a `gate=` kind, or a `TIP GATE:` line from it.

R10. In retro, `_gated()` leaves bisect-scope attempts out of `check`'s median, as it already leaves out `land_rest`'s. A test in `tests/test_retro.py` fails if a bisect attempt's seconds move `check`'s median.

R11. `./check.sh --failed` is this repo's `bisect_check`. It reads attempt `SDLC_RED_ATTEMPT`'s output tail from `SDLC_RED_GATE` and names test ids only when all of these hold:
- the tail has pytest's summary line with `N failed`, and that line names no error;
- the tail has exactly `N` distinct `FAILED <id>` lines, the id ending at ` - ` or at the end of the line.

When it can name them, it runs pytest alone, told `--failed`. Otherwise it runs every step that a plain `./check.sh` runs. That includes when either variable is unset, when the file or the attempt can't be read, when there's no `FAILED` line (a ruff, format or validate failure), and when there are fewer ids than the count. It prints one line saying which it ran and why.

`tests/test_round_gate.py` covers this with its stand-in copy of `check.sh`, and the reader's own tests (marked `portable`) cover each case above. They fail if a nameable record runs any step but pytest, or if a record that can't be named runs fewer than all five steps.

R12. Under `--failed`, `tests/conftest.py` keeps only the collected items whose node ids the record names. It reads the record with the same reader as `check.sh`. Exit 5 (nothing collected) counts as a pass under `--failed` alone: the failing tests don't exist at that prefix. `--failed` together with `--round` or `--rest` is a usage error. A test fails on each of these.

R13. `check.sh`'s usage line accepts `--failed` and still refuses any other argument. The existing usage test in `tests/test_round_gate.py` is extended and fails otherwise.

R14. This repo's `.sdlc/config.toml` sets `bisect_check = "./check.sh --failed"`, with a comment saying that a prefix's pass only settles the bisect. This is checked by the `checks.md` section *bisect_check is set*.

R15. The docs say what the code now does:
- `docs/REFERENCE.md`'s *Configuration*, beside `round_check` and `land_rest`: the key, `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT`, `Scope: bisect`, and that a bisect pass never lands a change;
- the factory README's train paragraph;
- `plugins/factory/skills/land/SKILL.md`'s `gate` bullet, which today promises "at most ⌈log₂ n⌉ more gates";
- `.sdlc/SDLC.md`'s *The gate and the slow gate*;
- `docs/CONTRIBUTING.md`'s paragraph on `check.sh`'s modes;
- `train.py`'s module docstring.

This is checked by the `checks.md` section *docs name bisect_check*, which greps each file for `bisect_check` or `--failed`.

## Design

**One rule, one place.** `train.py` gets `bisect_for(state, name)`, built the way `land_rest_for()` is. It returns `(command, env, bisects)`, or None, which means run `check`. It returns a value only when all of these hold:
- the base branch names `bisect_check`;
- `name` is live and isn't the last live change;
- `_tip_red(state)` finds a red at the tip.

`_tip_red(state)` returns the newest gate entry that isn't a bisect, at the tip's prefix and on the tip's stacked commit, when that entry is a FAIL. `env` holds `SDLC_RED_GATE`, the tip change's `worktree` from the state joined with `work_rel()` and the entry's `file`, and `SDLC_RED_ATTEMPT`, the entry's `attempt`. `bisects` is `"<file> attempt <k>"`. If the tip's worktree or record is gone, it returns None, so the prefix runs `check` and nothing goes unchecked.

- `_train_gate()` calls it after the reuse rules and names `bisect` in the step.
- `_gate_step()` calls it with `--land`, after `land_rest_for()` and only when that returned None. It sets `scope = "bisect"` and `extra = env`, and writes the `Bisects:` line beside `Scope:`.
- The leak scan still runs first and still makes the gate red with nothing run.
- A bisect gate holds a gate's weight of `[machine] slots`, like any other landing gate.

**Verdicts kept apart.** `_named_gate()` builds `verdicts` as today, with one filter on the entries it considers. An entry whose scope is `bisect` is dropped when its prefix is the tip's, or when its `bisects` isn't `_tip_red()`'s identity. So:
- `green == m` can only come from `check`, a reuse, or `land_rest`;
- a bisect pass that was checking one red can never settle another red after an ejection;
- the existing rule that ejects when red is next to green covers a bisect red unchanged (R8).

The reason text adds `by bisect_check` when the red verdict's scope is `bisect`.

The three readers in R9 share one predicate, `covers(g)`, which is false for a bisect-scope entry. It lives in `train.py` and the landing reaches it as `factory.train.covers`. `_named_gate()`'s tip check uses it too, so none of these readers can be left with its own idea of which gates count.

**The record told, not the ids.** The intent's Outcome says the command is "told where the red tip's gate record is". The plugin can't read a host's output for test ids, so it hands over the path and the attempt. It always tells the tip's red, even after the bisect has narrowed to a lower red, because the tip's red is the one full `check` run the bisect is narrowing.

**This repo's answer.** The record reader is a small standalone Python file under `tests/` (the plan names it). `check.sh --failed` runs it and `conftest.py`'s `--failed` imports it.
- It prints the ids and exits 0 when it can name them, and exits 1 otherwise.
- `check.sh --failed`, on exit 0, runs `exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --failed`. On exit 1 it runs the plain steps.
- An id that isn't collected at a prefix is green for that prefix. In the train that prompted this, the failing test was added by the change at fault itself, so it didn't exist at the prefixes below it.
- A failure outside pytest has no `FAILED` line, because `check.sh` stops at the first step that fails. So a red from ruff, the format check or the validator always runs the whole check (open question 1).

**Edge cases.**
- A train of one, or a red at prefix 1, never bisects (red is next to green at 0), as today.
- A flaky test that passes at every prefix ejects the tip change, as a full gate would today.
- An id garbled by a space in a parametrize id never matches, so it reads green and can only send the ejection to the wrong change. The new tip is still gated whole (Constraints).
- A timeout or a busy answer from `bisect_check` parks or goes red as any gate does.

**Boundaries.** It always gates a tip, and anything that lands, by `check` or the reuse rules. It never reads a host's output itself. It never treats a bisect pass as a landing verdict. It never changes what runs for a host that leaves the key unset. It adds no feature the intent didn't ask for: the board's gate estimates and retro's `land` spreads still include bisect attempts, as they already include `land_rest`'s (see the questions).

## Contracts touched

- **The base branch decides what runs** (`_base_command()`, AGENTS.md *Ship*, the factory map). `bisect_check` is read only from the base branch (R2), so a change can't narrow its own bisect.
- **`_run_check()` is the one place the factory runs a host's check.** The bisect goes through it, with `child_env()` and `extra`. `BISECT_ENV` is stripped from every other child (R5), as `ROUND_ENV` is.
- **Nothing lands without `check`, or `round_check` and `land_rest`, on its tree** (REFERENCE.md *Configuration*, SDLC.md). This stays true because a bisect verdict is never a tip's or a change's cover (R7, R9). The tip after any ejection is gated whole.
- **Records are vouched, and they're committed.** The bisect attempt goes into the same vouched `land-<n>.gate.md` through the same write. `Bisects:` names a relative path, so neither the leak scan nor `test_nothing_local` ever sees a machine path. The absolute path exists only in the child's environment.
- **`run_records.py` is the one reader of a run's records.** `SCOPE_RE` widens there. `factory.py`'s `read_gate_file()` already uses that regex, so there is no copy to keep in step.
- **`Sdlc-Landed`'s `gate=` kinds are a contract** (metrics.py's docstring). No kind is added or changes meaning, because R9 keeps a bisect pass out of `gate_kind()`.
- **`[review] sensitive` names `train.py` and `check.sh`**, so this change gets the deep review.
- **The scripts run on Windows.** The new reader opens text with `encoding="utf-8"` and writes nothing. Its tests are `portable`. `check.sh` is this repo's alone and already runs under bash.
- **Config keys.** The key is additive, its default keeps today's behaviour, and it is not `breaking`: no `RETIRED_KEYS` or `TEMPLATE_READS` entry. `defaults/` and `guide/` are untouched, so no `sdlc.py record` is needed.
- No invariant needs to change.

## Alternatives rejected

- **The plugin reads `FAILED` lines itself.** Rejected: `[commands] check` can be any command in any language, and only the host knows whether its failure was a test (intent; design notes).
- **Pass the failing ids, or the output tail, in the environment.** The ids would need the plugin to parse output. The tail can run into Windows' 32 KB limit on one variable, and the intent's Outcome names the record's location. A path and an attempt number are small and exact.
- **A full gate on the red prefix before ejecting it.** It would add one full run (6–7 minutes here) to every bisect, to guard against a wrong host answer. The Constraints already allow that, since a wrong answer only ejects the wrong change and the new tip is gated whole. It's the default not taken; open question 3 leaves it to the person.
- **Count a bisect pass as a landing gate when `bisect_check` happens to equal `check`.** Rejected: two meanings for one verdict is how a run of one test would land a stack. The design notes' second decision.
- **Keep bisect passes across an ejection.** Rejected: a pass is green only for the failures it was told about. After an ejection the new tip can fail on others, and a full-check green there would be needed to blame the change above it (R7(b)).
- **Use `round_check` for the bisect.** It narrows by the paths a change touched. A prefix's paths are the whole stack below it, so it narrows nothing here.
- **Subtraction: drop the bisect and eject the tip change, or keep a longer tail.** Ejecting the tip blames whichever change came last. A longer `GATE_TAIL` would make every record bigger and still wouldn't make the bisect cheaper. Cutting the full check's own time is a separate job and doesn't reduce the number of gates.
- **Bisect a red build too.** The intent doesn't ask for it, and `_train_build()` says why it is never bisected.

## Verification

- `./check.sh`: every step green, with pytest's summary showing no `failed`.
- `uv run --group dev pytest -q tests/test_train.py tests/test_land.py tests/test_round_gate.py tests/test_retro.py -n auto --dist worksteal`: green. The new R3–R13 tests are collected; `-k bisect` lists them.
- `uv run --group dev pytest -q -m portable`: green, including the reader's tests.
- `env -u SDLC_RED_GATE ./check.sh --failed`: prints that it ran the whole check because it was told no record, then runs every step.
- `SDLC_RED_GATE=<fixture record> SDLC_RED_ATTEMPT=1 ./check.sh --failed` on a fixture whose tail ends `FAILED tests/test_x.py::test_y` and `1 failed, 10 passed in 1.00s`: prints that it ran 1 test id, and runs only that test.
- `uv run --quiet --script scripts/sdlc.py config`: shows `commands.bisect_check` as `./check.sh --failed` here, and null in a scratch repo without the key.
- The person's, not a requirement's check: the next real train in this repo whose tip is red. Each bisected prefix's attempt should read `Scope: bisect` and take seconds, not minutes. The change at fault should be ejected, and the new tip gated by `./check.sh` in full (no `Scope:` line). A real landing runs the factory's agents, so it isn't unattended or free.

