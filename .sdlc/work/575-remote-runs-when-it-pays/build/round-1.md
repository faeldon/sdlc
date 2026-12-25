I built all of R1–R12, test first, and the full check passes. Its last run went remote and passed. This time every cited command ran on its own, with no pipe, and nothing has been edited since that last check.

That run also showed the new line live from this repo's remote: `SDLC-REMOTE-CHECK: 320.0`. The factory that ran the check is the main checkout's copy, which doesn't write the new history fields yet. So the overhead side of the live check can only happen after this change lands.

**Slices built**
1. **History rows carry seconds and scope (R5).** `_held_run()` and `cmd_check()` now pass the command's own `seconds` and its `scope` to the history row, using the `done` dict that `machine_slots()` already takes. The whitelist of fields is `HISTORY_FIELDS` in `factory.py`. The trim now keeps each `(step, level, size, scope)` apart, and `measured_cores()` is unchanged.
2. **The local figure (R4).** `measured_seconds()` is pure and reads by step, level and scope, at the 90th percentile by nearest rank. Which `(step, level, scope)` each pair reads is in `REMOTE_LOCAL`, a separate table, so `REMOTE_PAIRS` still has exactly its three keys.
3. **The remote reports its check time (R7).** `remote_gate.check_seconds()` works out the longest job's span over its gate steps. `poll()` prints `SDLC-REMOTE-CHECK: <seconds>` once after a 0 or 1 verdict, before the verdict's own lines, so a red run's last line is still its run number.
4. **The overhead (R6).** `remote_overhead()` works on a single run. A remote row gets `remote` and `overhead`, and `measured_overhead()` takes the median. Remote rows also carry `seconds` and `scope`, because R6 subtracts from "its seconds".
5. **The rule in the gate (R1–R3, R8, R10).** `remote_pays()` is called once, before any run, and only where a remote would run and there is no leak. A short step runs its local command at once on a gate's share, and its attempt has a `why` and no `Remote:` line. The `Weighed:` line goes after `Reused:` and before `Remote:`, and the output gets `weighed`.
6. **The rule in `check` (R9).** When the rule keeps the check here, `check` runs as it would with no remote, prints one stderr line, and writes its ledger row as `scope: full`.
7. **Checks and docs (R11, R12).**

**Breaking each requirement's code**
- **R1:** with `if here: remote = None` disabled, `test_a_short_step_runs_here_by_the_rule` went red on all four pairs ("the remote ran though the step is short").
- **R2:** with `<` changed to `<=`, `test_a_long_step_still_runs_remote_first[120.0-60.0]` went red: no `so remote` line.
- **R3:** with the floor lowered to `HISTORY_MIN - 1`, `test_too_few_figures_run_the_remote_as_today[local]` and `[overhead]` went red.
- **R4:**
  - Dropping scope from the match turned `test_the_local_figure_reads_its_own_scope_alone` red (30.0 instead of 600.0).
  - Taking the 50th percentile instead of the 90th turned `test_the_local_figure_is_the_90th_percentile` red (10.0 instead of 18.0).
- **R5:**
  - Dropping `seconds` from `_held_run`'s and `cmd_check`'s rows turned `test_a_gate_row_records_its_seconds_and_scope[round, land, check]` red.
  - Leaving scope out of the trim key turned `test_the_history_trims_by_scope` red.
  - Making `measured_cores()` skip `scope: full` rows turned `test_fit_admission_ignores_the_new_fields` red. That test first stayed green by coincidence, so I rewrote its data until the break failed it.
- **R6:**
  - Removing the clean-75 guard turned `test_no_overhead_from_a_75_a_timeout_or_a_bad_line[75]` red.
  - Removing the timeout guard turned `[timeout]` red.
  - Removing `over <= seconds` turned `[negative]` red.
  - Reading the first `SDLC-REMOTE-CHECK:` line instead of the last turned `test_a_remote_run_records_its_overhead[last line]` red.
- **R7:** inverting the print condition turned `test_a_finished_run_reports_its_check_time` (both cases) and `test_no_check_time_without_step_times_or_on_a_fallback` (four cases) red.
- **R8:** putting `Weighed:` first turned `test_the_weighed_line_sits_before_remote[round, bisect]` red. The `[land]` case stays green because a landing attempt has no lines before it. `test_a_kept_here_attempt_reads_as_local` rests on the existing `read_gate_attempts()` and had no break of its own.
- **R9:** with the check's `if here` disabled, `test_check_runs_here_by_the_rule` went red.
- **R10:** dropping `and not leaks` turned `test_nothing_is_weighed_without_a_remote_to_run[leak]` red. Its `build`, `land_rest` and `no key` cases hold only because `REMOTE_PAIRS` has no pair for them.
- **R11, R12:** proved by `checks.md`, sections *No new switch* and *The docs say when a remote pays*. Both pass under `sdlc.py accept 575`.

I put every broken line back with Edit, and the four spec test files passed again afterwards.

**Tests run**
- The four spec files together (`test_factory_gate`, `test_machine`, `test_remote_gate`, `test_modules`): 1020 passed, including the existing 567 and 572 remote tests, unchanged.
- The doc and suite-shape files (`test_modules`, `test_feature_map`, `test_nothing_local`, `test_skills`, `test_suite_shape`): 871 passed.
- `ruff check` and `ruff format --check`: clean.

**Docs that restate the rule** (found with `git grep` for the three remote keys and for the history file)
- `docs/REFERENCE.md`: the three key comments, the `round_remote`, `factory.py check` and landing-remote paragraphs, the `SDLC-REMOTE-CHECK:` contract, and the history file's description under measured fit. Rerunning the search this time also turned up the two "first when set" mentions in the retrospective's `gate_fail` description, which now say "and it pays".
- `plugins/factory/README.md`: the round, landing and bisect remotes, `check`'s, and the history file's description.
- `docs/CONTRIBUTING.md`, `.sdlc/SDLC.md`, the comment in `.sdlc/config.toml`, and the docstrings of `remote_gate.py`, `cmd_gate()` and `cmd_check()`.

**`plan.md`:** now names the helpers I added (`weighed_text()`, `_history_figure()`, `_nearest_rank()`), the extra history-file doc edits, and two extra tests (`test_the_history_trims_by_scope`, `test_the_overhead_figure_is_the_median_of_its_own_key`).

**`notes.md`:** nothing left there.

- PERSON: once this lands, run `./check.sh --round --remote` with `gate.mirror` set. Confirm that its `remote-gate` row in `sdlc-factory-machine-history.jsonl` carries `remote: round_remote` and an `overhead` of about 60–90 s. After five such runs, confirm a round's gate record says `Weighed: … so remote`. The `SDLC-REMOTE-CHECK:` line itself is already seen in this round's check. The maintainer.

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_gate.py tests/test_machine.py tests/test_remote_gate.py tests/test_modules.py
$ uv run --group dev pytest -q tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_skills.py tests/test_suite_shape.py
$ git grep -n "round_remote\|land_remote\|bisect_remote" -- docs README.md plugins/factory/README.md .sdlc/SDLC.md .sdlc/config.toml AGENTS.md
$ git grep -n "machine history\|MACHINE_HISTORY\|machine-history" -- docs README.md plugins/factory/README.md AGENTS.md
$ uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --quiet --script scripts/sdlc.py accept 575
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 575
```
