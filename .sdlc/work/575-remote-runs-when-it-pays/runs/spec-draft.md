---
id: 575
slug: remote-runs-when-it-pays
kind: spec
created: 2026-12-25
updated: 2026-12-25
---

# 575 — A remote runs only when it pays · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Facts checked in the code before designing: 572 has landed in this tree (`REMOTE_PAIRS` in
`factory.py` holds `round`, `land` and `bisect`, and `_gate_step()` tries the pair's remote first).
`factory.py check` tries `round_remote` first through `_remote_check()` (571), and on its clean 75
runs the full `check` here. Every held block already writes a `MACHINE_HISTORY` row (step, level,
size, cores, at) in the git common dir, through `machine_pool._use_end()`, once it has held
`HISTORY_MIN_WALL` (2 s). A remote's run already writes rows as `step: remote-gate`, never `gate`
(567 R9). The factory reads nothing of GitHub: what a remote did reaches it only as the host
command's exit, output and seconds.

1. **R1. A short step runs here.** Where `_gate_step()` would run a pair's remote first (a build
   round's or patch round's `round_check`, a landing's full `check`, a bisected prefix's
   `bisect_check`), and the step's local figure (R4) is under `REMOTE_PAYS` (2, a constant like
   `REMOTE_FALLBACK_EXIT`, no key) times the remote key's overhead figure (R6), the remote doesn't
   run. The local command runs here at once on a gate's share (`kind: gate`, `step: gate`),
   admitted as any gate is, and the attempt is the one that gate would write with no remote key,
   plus the `Weighed:` line (R8). Test `test_a_short_step_runs_here_by_the_rule`
   (`tests/test_factory_gate.py`), once per pair: it fails if the remote's marker file appears, if
   the hold is `agent`/`remote-gate`, or if the record has a `Remote:` line.
2. **R2. A long step still runs remote.** With both figures and a local figure at or over twice
   the overhead, the remote runs first exactly as today, its 75 falling back to the local command.
   Test `test_a_long_step_still_runs_remote_first`: it fails if the local command runs before the
   remote, or if the remote's 75 no longer falls back.
3. **R3. Too few figures leave today's behaviour.** With fewer than `HISTORY_MIN` (5) usable rows
   on either side, among the last `HISTORY_ROWS` (20), the remote runs first as today and the
   record has no `Weighed:` line. A usable row has the fields its side reads (R4, R6). These count
   for nothing: rows written before this change (no `seconds`, `scope` or `overhead`), rows of
   another step, level, scope or remote key, a history file that won't read, and a line that
   won't parse. Test `test_too_few_figures_run_the_remote_as_today`: 4 usable rows on one side and
   20 unusable ones of each kind, and the remote must run with no `Weighed:` line.
4. **R4. The local figure is this step's own past, by scope.** It is the 90th percentile by
   nearest rank (`HISTORY_PERCENTILE`) of the `seconds` in the last `HISTORY_ROWS` usable rows
   whose step, level and scope are the ones the local command runs at:

   | pair | step | level | scope |
   | --- | --- | --- | --- |
   | `round` (build and patch rounds) | `gate` | `normal` | `round` |
   | `land` | `gate` | `land` | `full` |
   | `bisect` | `gate` | `land` | `bisect` |
   | `factory.py check` | `check` | `normal` | `full` |

   Nothing narrows it further: the diff, `SDLC_CHANGED` and the round's `Changed:` digest are never
   read. Pure tests `test_the_local_figure_reads_its_own_scope_alone` and
   `test_the_local_figure_is_the_90th_percentile`: a `round` row counted for a `full` step, or a
   wrong rank, fails them.
5. **R5. Every local run records its own time.** The history row of a held gate or check block
   that ran its command gets two more fields. `seconds` is the command's own time, as
   `_held_run()` (or `cmd_check()`) measures it, which is the attempt's `Seconds:` for a single run.
   `scope` is the attempt's scope (`full` for `check`). Trimming (`_append_history()`) keeps the last
   `HISTORY_ROWS` of each (step, level, size, scope). `measured_cores()` and admission by fit are
   unchanged. Tests in `tests/test_machine.py`: `test_a_gate_row_records_its_seconds_and_scope`,
   and `test_fit_admission_ignores_the_new_fields`, which checks that the same rows give the same
   `measured_cores()` with and without them. Either fails on a regression.
6. **R6. The overhead figure is the remote's own past.** A remote run's `remote-gate` history row
   gets `remote: <key>`. It also gets `overhead`, which is its `seconds` less the seconds on the
   last `SDLC-REMOTE-CHECK: <seconds>` line in its output. `overhead` is written only when all of
   these hold:
   - the run decided (any exit but a clean `REMOTE_FALLBACK_EXIT`, within `GATE_TIMEOUT`);
   - the value is a finite number of 0 or more;
   - the value is no more than the run's own seconds.

   Otherwise the row has no `overhead`. The figure is the median by nearest rank of the last
   `HISTORY_ROWS` `overhead` values of rows naming the same remote key, at any level. The gate's
   and `factory.py check`'s remote runs both teach it. Tests `test_a_remote_run_records_its_overhead`
   and `test_no_overhead_from_a_75_a_timeout_or_a_bad_line`: they fail if a 75, a timeout, a
   missing line, a negative value or one larger than the run's seconds leaves an `overhead`.
7. **R7. This repo's remote reports its check's own time.** After a verdict of 0 or 1,
   `tests/remote_gate.py` prints `SDLC-REMOTE-CHECK: <seconds>` once. The value is the longest
   job's span, from its first gate step's (`GATE_STEPS`) `startedAt` to its last gate step's
   `completedAt`, as the polled run's `jobs` give them, to one decimal. It prints nothing when a
   time is missing or won't parse, and never on 75. Tests in `tests/test_remote_gate.py`:
   `test_a_finished_run_reports_its_check_time` (the fixture's `PASSED_RUN` and `RED_RUN` say
   `230.0`) and `test_no_check_time_without_step_times_or_on_a_fallback`.
8. **R8. The attempt says how the rule went.** An attempt the rule weighed with both figures has
   one line, `Weighed: <local_key> <L>s here, <remote_key> <O>s overhead, so here` (or
   `, so remote`), figures to one decimal. It goes after any `Reused:` line and before `Remote:`,
   so `Remote:` stays the last line before `Build:` and every existing line keeps its place. The
   output's `weighed` holds the same text. An attempt kept here also has `why` naming the rule and
   both figures, and has no `Remote:` line. A remote the rule chose that then exits 75 keeps its
   `Weighed: … so remote` line and the 75's `why`. `run_records.read_gate_attempts()` still reads
   a kept-here attempt as `remote` None and its scope as before, so the retrospective counts it as
   local. Tests `test_the_weighed_line_sits_before_remote` and
   `test_a_kept_here_attempt_reads_as_local`.
9. **R9. `factory.py check` follows the same rule.** Where it would try `round_remote`, a local
   figure (step `check`) under twice `round_remote`'s overhead runs `check` here as it would with
   no remote. It prints one stderr line naming the rule and both figures, and writes its ledger
   row as a local check's (`scope: full`). Test `test_check_runs_here_by_the_rule`: it fails if
   the remote runs or the ledger row says `scope: round`.
10. **R10. The rule weighs only where a remote would run, and runs nothing to do it.** A leaked
    landing attempt, `--build`, a `land_rest` remainder and a step with no remote key are never
    weighed and never get a `Weighed:` line. Weighing reads `MACHINE_HISTORY` alone: no host
    command, no `gh` call, no new git call. Test `test_nothing_is_weighed_without_a_remote_to_run`:
    each case with full figures, and any `Weighed:` line fails it.
11. **R11. No new switch.** `REMOTE_PAIRS` keeps its three keys, no `[commands]` key is added (no
    `accept_remote`, no threshold, no factor), and `DEFAULTS` gains nothing. Check: `checks.md`
    section *No new switch* (a deliberate revert alone could break it).
12. **R12. The docs say "runs first when it pays".** These all say a remote runs first only when
    the step's own history doesn't show it's short:
    - `docs/REFERENCE.md`: the comments on `round_remote`, `land_remote` and `bisect_remote`, the
      paragraphs on `commands.round_remote` and on a landing's remotes, and the host's contract
      for `SDLC-REMOTE-CHECK:` (optional; without it the remote always runs first);
    - `plugins/factory/README.md`, where it says `round_remote`, `land_remote` and `bisect_remote`
      run first;
    - `docs/CONTRIBUTING.md`, *The round gate off this machine*;
    - `.sdlc/SDLC.md`, *The gate and the slow gate*;
    - the comment over `round_remote` in `.sdlc/config.toml`;
    - `tests/remote_gate.py`'s docstring, which also names the line it prints.

    Check: `checks.md` section *The docs say when a remote pays*, with a grep for each.

## Design

**Where it sits.** `_gate_step()` already picks `pair = REMOTE_PAIRS.get(...)` and `remote`. A new
pure function in `factory.py`, `remote_pays(rows, pair, level) -> (here, local, overhead)`, runs
just before `if remote is not None:`. Its rows come from `machine_pool._history_rows(_slot_dir(root))`
and are read once. It returns `here=None` when either figure is missing (R3). When `here` is
true, `remote` is set to None for the run, and a local run on a gate's share follows: the hold and
the `Command:` line are the ones the no-remote branch already uses. The `weighed` text is
kept and written into `said` after `Reused:` and before `Remote:` (R8). `cmd_check()` asks the
same function before `_remote_check()`, with the `check` row of R4's table (R9). The readers
(`measured_seconds()`, `measured_overhead()`) and `REMOTE_PAYS` live in `factory.py` beside
`REMOTE_PAIRS`, not in `machine_pool.py`, which defines no constant (`test_machine_pool_defines_no_constant`)
and keeps only the pool's own entries (`MACHINE_NAMES`). The pool keeps `_history_rows()` and
the writer.

**What each side owns.**

- *Local seconds* are written by the run that took them. `_held_run()` already measures `seconds`,
  and hands it and the scope to the block's history row through the `done` dict that
  `machine_slots()` already takes (574). `_use_end()` puts them in the row it already writes. The
  row is still written only past `HISTORY_MIN_WALL` (2 s), so a gate under 2 s never gets a local
  figure and stays remote. That is no slower than today, and noted rather than changed: lowering
  the floor would bring back the fit-weight drop that 375 fixed.
- *Overhead* is worked out here, by the factory's own clock. It is the remote command's seconds
  (push, dispatch, queue, setup, polling latency, and `check.sh`'s validates after a pass) less
  the seconds the remote says its check took, which is the one thing only the remote knows. A
  host's remote command may print the `SDLC-REMOTE-CHECK:` line. Without it the host has no
  overhead figure, and the remote always runs first. The line is a signal alone, like
  `SDLC-PROBE:` and `SDLC-BUSY-*`, matched by a regex beside `BUSY_RE`, its last occurrence
  counting. It is a measure, never a verdict, and is never vouched. A forged value only moves
  where the host's own gate runs, and the local gate still runs in full.
- *The rule*: `here = local < REMOTE_PAYS * overhead`, strictly. Local is a high percentile (90th)
  and overhead the median. So a borderline step goes remote, which is today's behaviour.

**Edge cases.**

- The rule decides once per attempt. A remote it chose that exits 75 falls back as today and is
  not weighed again.
- A step kept here that gets a busy answer parks as any local gate does. A patch round still never
  parks.
- While the rule keeps a step here, its local rows keep refreshing, so a suite that grows past
  twice the overhead goes back to the remote. While a step runs remote, its local rows age without
  refreshing (only a 75's fallback adds one), so a suite that shrinks is noticed only after
  fallbacks. That is accepted: the figures are facts, and nothing guesses.
- A host that sets a remote key before any local run of that scope never has a local figure, so
  its remote always runs first, as today.

**Boundaries.**

- Always: today's behaviour with too few figures; a gate's share for a step kept here; the
  `Weighed:` line whenever both figures were read.
- Asks first: nothing. This is mechanism within what a key already allows.
- Never: a new key or switch, a size guessed from the diff, a GitHub call from the factory, a
  change to fit admission, or a moved record line.

## Contracts touched

- **An existing key's meaning changes, loudly.** `round_remote`, `land_remote` and `bisect_remote`
  go from "runs first" to "runs first when it pays". This is the intent's own contract change, the
  reason this change is Tier 2. It is not `breaking` in setup's sense: no key is renamed or
  dropped, and no template heading is read, so no `RETIRED_KEYS` or `TEMPLATE_READS` entry. A
  host's config works unchanged, and only a host whose history shows a short step sees a
  difference. REFERENCE.md says so (R12).
- **Mechanism vs. policy.** The plugin knows nothing of a host's remote. The overhead comes from
  the host command's own seconds and an optional line it prints, never from reading GitHub. The
  factory calls no `gh`, and `tests/remote_gate.py` (this repo's host command) reads the job steps
  it already polls. The factor 2 is the person's constant, mechanism alike for every host.
- **`_run_check()` is the one place the factory runs a host's command.** Unchanged: weighing runs
  nothing (R10).
- **Every heavy step holds its weight of `[machine] slots`.** A step kept here holds a gate's
  share, as a fallback does today. The remote's agent slot is simply not taken.
- **A record is a verdict only while the ledger vouches for it.** The `Weighed:` line is part of
  the attempt and vouched with it. `MACHINE_HISTORY` stays a measure, never vouched (366), and
  only moves where a step runs, never its verdict.
- **Run records are parsed in `run_records.py` alone.** No new parser there: `Weighed:` is read by
  no code, and `read_gate_attempts()` reads a kept-here attempt as before (R8).
  `MACHINE_HISTORY` is the pool's file, not a run record.
- **`machine_pool.py`'s boundary** (`tests/test_modules.py`). The writer changes stay in
  `_use_end()` and `_append_history()`. The new readers and the constant go in `factory.py`, so
  `MACHINE_NAMES` and `MACHINE_STAYS` hold as they are, and the docs name none of the pool's
  functions beyond `MACHINE_DOC_NAMES`.
- **`[review] sensitive`.** `tests/remote_gate.py` is on the list, so the change gets the deep
  review. `check.sh` and `.github/workflows/gate.yml` are untouched.
- **Nothing public names the mirror or the agent.** The new line holds a number alone, after the
  redactor. The gate record's tail, committed with the change, may carry it.
- **Windows.** No new import. History writes still go through `_record_write()`, and no new
  subprocess is added.
- **The base branch.** The rule reads which keys exist from the base branch's config, as
  `_base_command()` does today, and no git call names `main`.

## Alternatives rejected

- **A per-type on/off setting** (full checks, bisection, round checks, patch checks, acceptance
  checks). The person proposed it, and it was turned down in discussion: each remote key's
  presence already is that switch. `round_remote` covers build and patch rounds (one gate at round
  scope), `land_remote` and `bisect_remote` came with 572, and acceptance has no key.
- **A threshold in config.** The rule's inputs are measured, and its one constant is the person's.
  A key would be a guess each host has to keep up to date.
- **The gate records' `Seconds:` as the local figure.** A fallback attempt's `Seconds:` sums the
  remote's run and the local one. The records sit in each change's folder, spread over worktrees,
  and a closed change's are gone from disk. And "here" means this machine, which only the git
  common dir's history is.
- **The factory reading the run's job steps through the tracker or `gh`.** That ties mechanism to
  one host's remote and gives the factory a GitHub call it doesn't make today. The remote's helper
  already holds the jobs JSON and reports one number.
- **The remote reporting its overhead whole.** It can't see the factory's side (the wait for its
  slot, `check.sh`'s validates after a pass, the last poll's latency). The factory's clock covers
  those, so the remote reports only what only it knows.
- **Comparing the remote's whole time with the local time.** That is a different rule from the
  person's. And a remote that takes as long as the local run still saves the machine's cores, so
  the person's rule (twice the fixed cost) is the one that weighs what the remote costs.
- **Sizing a round from its diff** (`SDLC_CHANGED`, the trigger paths). The intent forbids guessing
  a step's size from its diff. Scope is the one split, because the command itself differs.
- **Using `size` (566) for the scope.** It would split `measured_cores()`' gate rows and change fit
  admission as a side effect. A separate `scope` field leaves fit as it is.
- **The subtraction: drop the remote keys, or make local the default.** This repo's gates run
  minutes, so the remote keeps the machine free for agents. Removing it would undo 565-572 for a
  saving no gate here would see today.
- **A fresh local run now and then to refresh a remote step's figure.** That spends a full local
  gate to measure. The facts already arrive from 75 fallbacks and from steps the rule keeps here.

## Verification

- `./check.sh`: green, and `ruff`, the format check, pytest and `claude plugin validate --strict`
  all pass.
- `uv run --group dev pytest -q tests/test_factory_gate.py tests/test_machine.py tests/test_remote_gate.py tests/test_modules.py -n auto --dist worksteal`:
  the R1-R10 tests pass, and the existing 567 and 572 remote tests pass unchanged, since with no
  history their fixtures weigh nothing.
- `uv run --group dev pytest -q -k "weighed or by_the_rule or overhead or check_time or too_few_figures"`:
  the new tests alone pass.
- `checks.md` *No new switch* and *The docs say when a remote pays*: each grep finds what it
  names. `factory.py accept` runs them.
- The person's, since a run against the real mirror spends its runner minutes (SDLC.md, *Checks
  only a person runs*):
  - One `./check.sh --round --remote` with `gate.mirror` set ends with a
    `SDLC-REMOTE-CHECK: <seconds>` line, and the run's `remote-gate` row in
    `sdlc-factory-machine-history.jsonl` carries `remote: round_remote` and an `overhead` of about
    60-90 s.
  - After five such runs, a factory round's gate record has
    `Weighed: round_check …s here, round_remote …s overhead, so remote`, with a local figure of
    several hundred seconds.

