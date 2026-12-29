---
id: 670
slug: tests-fewer-launches-one-parse-no-clock-waits
kind: spec
created: 2026-12-29
updated: 2026-12-29
---

# 670 — Tests launch fewer children, parse the scripts once and wait on events · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

The change has three parts that share files but not mechanisms: (a) real launches run in-process,
(b) each script parsed once, (c) clocks and sleeps replaced by signals. Each requirement below
belongs to one part. The seconds each part saves are the review's estimate, not a requirement. The
person re-measures them (Verification). Each requirement here holds the code's behaviour or its
shape. Test names are the base branch's, and none is renamed. The `checks.md` sections named below
are this change's.

Part (a): real launches run in-process

1. R1. `tests/test_factory_seed.py` and `tests/test_factory_spike.py` each turn on
   `tests/in_process.py`'s mode for every test not marked `real_processes`, through an autouse
   fixture shaped like `tests/test_land.py`'s `_in_process`, on the `factory` and `sdlc` the file
   takes from `tests/factory_helpers.py`. Check: `in_process._Guarded` fails, as it starts, any
   test there that starts `sdlc.py`, `factory.py` or `uv … --script` outside the boundary set, so
   a green run of the two files shows none does. Removing the fixture would pass silently, only
   slower, so the `checks.md` section *Seed and spike run in-process* greps each file for its
   `in_process.in_process(monkeypatch, factory, sdlc)` call.
2. R2. These tests keep real processes. Each carries `@pytest.mark.real_processes` and is named
   in `REAL_PROCESS_TESTS`: `test_seed_runs_through_the_cli_for_one_id_or_several` (starts
   `factory.py`), `test_open_seed_writes_the_approved_intent` (one full open through `uv run
   --script`), `test_spike_check_holds_the_pool_and_writes_no_record` (its check runs `sdlc.py
   status` as a process), `test_spike_runs_only_git_and_sdlc` (it stands in for `Popen` itself)
   and `test_spike_runs_through_the_cli` (starts `factory.py`). Check:
   `test_the_boundary_set_is_named` (R3), and the guard, which fails each of them unmarked.
3. R3. The boundary set stays one list, `REAL_PROCESS_TESTS`. `test_the_boundary_set_is_named`
   reads every `tests/test_*.py` whose text names `real_processes`, no longer only
   `test_train.py` and `test_land.py`, and still holds the marked tests and the list equal. Check:
   the test itself, extended to assert that it found a marked test in `test_factory_seed.py` and
   one in `test_factory_spike.py`, so a reader of two fixed files fails it.
4. R4. These tests turn the mode on for themselves alone, by calling
   `in_process.in_process(monkeypatch, factory, sdlc)` on their file's loaded modules:
   - `test_a_second_train_round_asks_the_marshal_first` (`tests/test_patch_round.py`, on
     `trains.factory` and `trains.sdlc`);
   - the three fresh tests in `tests/test_factory_gate.py`:
     `test_fresh_fast_forwards_a_change_behind_the_base`,
     `test_fresh_resolves_what_git_can_and_stops_on_a_real_conflict` and
     `test_fresh_refuses_a_real_conflict_for_the_person`;
   - in `tests/test_autopilot.py`, `test_candidates_come_from_the_real_status_json`,
     `test_goals_come_from_the_real_status_json` and `test_status_json_gives_the_open_outcomes`;
   - in `tests/test_factory_loop.py`, the seven off-list check tests from
     `test_snapshot_records_the_checks_the_read_only_list_refuses` to
     `test_a_restarted_run_is_told_its_off_list_checks_again`;
   - in `tests/test_factory_decisions.py`, `test_upgrade_writes_the_record_then_the_tier`,
     `test_upgrade_moves_no_head`, `test_an_upgrade_cut_short_finishes_on_rerun`,
     `test_no_second_upgrade`, `test_the_spec_prompt_offers_the_nits_on_the_intents_paths` and
     `test_an_autopilot_spec_prompt_offers_no_nits`.

   Check: the guard fails any of them that still starts a script process. The `checks.md` section
   *Named tests run in-process* reads each named test's body (by name, through `ast`) and fails on
   one that doesn't call `in_process.in_process(`.
5. R5. `tests/test_factory_tune.py`'s autouse `_no_core_run` sends every `_sdlc` call but `tune`
   to `in_process.sdlc_stand_in(factory, sdlc)`, with `sdlc` taken from `tests/factory_helpers.py`.
   Today it sends them to the real launcher. `test_tune_prints_a_key_a_line_and_writes_nothing`
   keeps `REAL_SDLC`. Check: the file's tests pass, and the `checks.md` section *Named tests run
   in-process* also fails if `_no_core_run` no longer names `sdlc_stand_in`.
6. R6. `tests/in_process.py` gains one public helper, `run_main(factory, sdlc, main, argv, cwd,
   env)`. It runs `main` under `_as_a_child(…, step=False)` and returns `(exit, stdout, stderr)` as
   a child process would, exit read through `_exit()`. Four calls use it in place of a real launch:
   - in `tests/test_evals.py`: `vet --strict` (`test_every_fixture_passes_check`), `readiness`
     (`test_the_set_up_fixture_is_complete`) and `preflight 001`
     (`test_the_ship_case_reads_only_the_branches_preflight_names`), each with the fixture as its
     working directory and the environment minus `VIRTUAL_ENV`, as today;
   - in `tests/test_factory_agent.py`, `test_the_verifier_role_and_task_are_gone`'s three
     `factory.py agent` starts, still showing exit 2 and `invalid choice` on stderr.

   The scaffold's own `sh` and `uv` stay. Check: `test_in_process_sdlc_answers_as_the_script_does`
   (boundary set) is extended to compare `run_main`'s answer for one read-only command with a real
   child's. `tests/test_evals.py` is `portable`, so CI's Windows job runs the helper there. The
   guard isn't on in these files, so the `checks.md` section *Named tests run in-process* also fails
   on `"--script"` or `FACTORY_PY` left in those four tests.
7. R7. `test_every_module_cache_is_reset_or_named` (`tests/test_land.py`) computes
   `_module_empties()` once, into a local. Check: the test passes, and the `checks.md` section
   *Named tests run in-process* fails on more than one call to `_module_empties(` in its body.
8. R8. Every doc that says which files run in-process says the new truth:
   - `tests/in_process.py`'s module docstring and the comment above `REAL_PROCESS_TESTS`;
   - `pyproject.toml`'s `real_processes` marker text;
   - `docs/CONTRIBUTING.md`'s paragraph naming `tests/test_train.py` and `tests/test_land.py`;
   - the module docstrings of `tests/test_factory_seed.py` and `tests/test_factory_spike.py`
     ("runs the real `sdlc.py` through `factory._sdlc()`");
   - `test_the_boundary_set_is_named`'s docstring ("in the two files");
   - `test_candidates_come_from_the_real_status_json`'s ("no stand-in for `_sdlc`").

   Each says the real `sdlc.py` runs through its own `main()` in the test's process, and that the
   boundary set is the one list. Check: the `checks.md` section *The docs name the in-process
   files* greps for each old sentence's absence and for the seed and spike files' names in
   CONTRIBUTING's paragraph and the marker text.

Part (b): each script parsed once

9. R9. The push guard's `_function()` (`tests/test_skills.py`) reads a body from a table built by
   one split of the source on `"\ndef "`, memoised per source text. The table keeps the first
   definition of each name, cut at the next column-0 `def`, which is the text today's two-split
   expression gives. `_callers_of()` reads the same table. Check: `test_only_the_named_steps_push`
   and the seven cases of `test_the_push_guard_reaches_closing_py` pass, their names and every
   assertion as they are. `test_only_the_named_steps_push` is extended to assert that, for every
   `def` in `scripts/closing.py`, the table's body equals
   `source.split(f"\ndef {name}(")[1].split("\ndef ")[0]`, so a one-pass split that cuts a body
   differently fails.
10. R10. `tests/test_modules.py`'s `_tree()` is memoised per resolved path and returns the same
    tree object on every call. Every parse of a script file in that file goes through it; a planted
    source string is still parsed apart. No test edits a node of a memoised tree: `_Bare` keeps
    working on a re-parsed copy. The per-script facts are computed once:
    - `test_the_line_between_script_and_module_holds` keeps each file's `_reached(tree, via)` per
      `(path, via)` and takes the union per case, never one union per script;
    - `test_the_modules_are_loaded_by_path` reads the script's imports, `sys.path` reads and
      `spec_from_file_location` calls once per script and matches the module per case;
    - `test_the_line_between_landing_and_its_modules_holds` computes `_reached_in(module_tree,
      "landing")` once, outside its loop over `landing.py`'s functions.

    The five one-line wrapper tests stay. Check: every test in the file passes with its assertions
    as they are. `test_nearly_ready_is_one_rule_in_factory` is extended to assert `_tree(FACTORY_PY)
    is _tree(FACTORY_PY)`. The `checks.md` section *Each file parses a script once* fails on an
    `ast.parse(` of a `read_text(` in `tests/test_modules.py` outside `_tree`.
11. R11. `tests/test_windows.py` parses each file once per process, memoised by resolved path or by
    source text, behind `_function()`, `_calls()`, `test_every_portable_test_names_its_encoding`
    and `test_every_portable_test_s_helpers_name_their_encoding`. `conftest.py` is parsed once,
    not once per test file. `_function()` copies the node it finds before cutting its docstring.
    Check: `test_the_factory_s_shell_is_sdlc_s` is extended to assert that, after `_function()`
    has run, the memoised tree's `_sh` in `sdlc.py` still has its docstring, which fails if the
    cached node is edited in place. The file's portable tests still run on Windows.
12. R12. `ast.get_source_segment` is replaced by slicing the file's lines, split once, by
    `lineno` and `end_lineno`. This applies in `test_the_loop_never_reads_owed`
    (`tests/test_factory_sweep.py`) and to the same call in `tests/test_hand_gate.py` and
    `tests/test_modules.py`. Check: those tests pass, and the `checks.md` section *Each file parses
    a script once* fails on `get_source_segment` in the three files.
13. R13. `tests/lifecycles.py`'s `all_functions()` parses each script once per process and returns
    a fresh dict of the same nodes. `tests/test_stage_lifecycle.py`'s own parses of the scripts
    read from it. `tests/test_pull_request.py`'s static test parses each script once, not twice.
    Check: the lifecycle and pull-request tests pass. `test_stage_lifecycle.py`'s first caller of
    `all_functions()` is extended to assert that two calls give the same node objects in distinct
    dicts.

Part (c): clocks and sleeps

14. R14. The stand-in `claude` in `tests/train_driver.py` gains a `meet` entry: a folder and a
    count. On start, a session writes its own marker there. It then waits until the count of
    markers is there, up to a bound of its own (`MEET_WITHIN`, never `STARTED_WITHIN`), and logs
    whether it met. `test_train_run_starts_a_rounds_reviewers_together` and
    `test_the_loop_runs_a_pairs_steps_in_one_group` use it in place of `sleep: 1`. They assert that
    every session met, in place of comparing start and end stamps a second apart, and both stay in
    the boundary set. Check: the two tests. A session that starts only after another has ended
    logs that it didn't meet, which fails them.
15. R15. In each of these tests, a bound on elapsed time from above, or a timer started before the
    step it races, is replaced by the signal the step gives: the wait it yields, a count, or a
    marker. The bound is never just removed:
    - in `tests/test_factory_gate.py`, `test_two_gates_with_a_limit_of_one_run_one_after_the_other`,
      `test_a_killed_gate_frees_its_slot` and `test_a_killed_check_frees_its_slot`;
    - in `tests/test_hand_gate.py`, `test_a_killed_hand_gate_frees_its_slot` and
      `test_new_claims_a_number_while_a_hand_gate_waits`;
    - the bound at `tests/test_remote_gate.py:741`;
    - in `tests/test_machine.py`, `_busy_for` and the tests that use it;
    - `test_a_waiting_gate_says_its_place` (`tests/test_gate_queue.py`), whose final count
      assertion stays;
    - the bound at `tests/test_factory_park.py:404`.

    Where a killed holder's lock can go a moment late, the signal is "waited no longer than the
    holder lived", never `waited == 0.0`. Check: the named tests pass. The `checks.md` section *No
    clock bound in the named tests* reads each one's body (by name, through `ast`) and fails on a
    `time.monotonic()` or `time.time()` difference compared with `<`.
16. R16. One bound each:
    - **Probe and scope bounds.** `test_a_timed_out_probe_takes_its_children_with_it`
      (`tests/test_land.py`) and `test_a_timed_out_scope_takes_its_children_with_it`
      (`tests/test_host_cases.py`) drop their 10 s bound on a 2 s probe. They rest on the
      grandchild being gone and the run being read as timed out.
    - **CPU time in the child.** `test_none_reason_returns_quickly_on_many_equals_tokens`
      (`tests/test_retro.py`, portable) measures `time.process_time()` in its child, under the same
      1 s.
    - **Setup timeout.** `test_a_timed_out_setup_ends_its_whole_tree` (`tests/test_factory_seed.py`)
      sets `SETUP_TIMEOUT` to 2 s, long enough for the shell to write its pid file first. The
      asserted `timed out after …s` is formatted from that value.
    - **The Windows lock test.** `test_the_script_loads_and_claims_without_fcntl`
      (`tests/test_windows.py`) holds the first claim until the fake `msvcrt` has seen the second
      claim's failed try (an event the fake sets), not for 0.1 s.
    - **The static set's budget.** `test_the_set_passes_within_its_budget`
      (`tests/test_static_gate.py`) compares the child's user and system CPU seconds (`os.times()`
      around the one `subprocess.run`) with `BUDGET_S`. The comment on `BUDGET_S` in
      `tests/static_gate.py` says it is CPU time. `STATIC` is unchanged.

    Check: each test passes, and the `checks.md` section *No clock bound in the named tests* also
    covers the first three and the budget test.
17. R17. `tests/test_factory_stop.py`'s `test_a_stop_request_ends_the_session_and_keeps_what_it_streamed`
    and `test_a_stopped_child_whose_pipes_stay_open_ends_and_keeps_what_it_read` no longer write the
    stop request before the child is up. Their child writes it itself, after its first streamed
    line, at a path passed in its argv. `STOP_POLL` is patched short in those two tests alone. Their
    time bound becomes the child's own 30 s sleep, so a pass means the stop ended the child, not
    its own end. Check: both tests pass. Their figures assertion (the first line counted) no longer
    depends on the child printing within one poll. The first stays `portable`.
18. R18. In `tests/test_machine.py`, each test that expects a slot wait to expire sets `SLOT_POLL`
    to 0.02 and `SLOT_WAIT` to 0.26, and leaves `SLOT_GRACE` as it is. The assertions that move
    with these values (`:1570`, `:1600`, `:4271`, and the three `pool >=` bounds) move with them.
    Patched in the tests only: `tests/test_hand_gate.py` pins `sdlc.py`'s `SLOT_*` to the
    factory's. Check: the file passes, and the `checks.md` section *Slot waits keep their grace*
    fails on a `SLOT_GRACE` patch in the file or on a `SLOT_WAIT` of 0.3 left beside an expected
    expiry.
19. R19. A long ceiling whose waiter runs in the test's own process ends as soon as what it checks
    has happened, and still asserts a positive wait. This covers
    `test_a_waiting_ticket_names_its_cause`'s 3.0 s ceilings (`assert raised` kept) and the 1.5 s
    pair at `tests/test_machine.py:1782`. A ceiling whose waiter is a child process is left as it
    is. Check: both tests pass with their assertions.
20. R20. Real limits are shortened only where the check that must run out is alone in hitting
    them:
    - **Acceptance limits.** `test_the_default_limit_is_the_base_branchs`,
      `test_a_check_sets_its_own_limit_in_either_direction`,
      `test_a_raised_limit_lets_a_slower_check_finish` and `test_a_timeout_is_told_from_a_failure`
      (`tests/test_acceptance.py`) assert the limit that `_limits()` records, or wrap
      `_communicate_whole` in the test so only the hanging check's limit is shorter, with the real
      kill path kept. `test_accept_times_out`, `test_accept_timing_out_ends_its_whole_tree` and
      `test_a_timed_out_checks_output_is_text` keep a real limit. Their commands, and that of the
      scope test in `tests/test_host_cases.py`, are reshaped so what they assert doesn't need the
      child to get going inside the limit.
    - **The landing's limits.** `test_a_check_out_of_time_is_recorded_as_timed_out`
      (`tests/test_land.py`) uses the same wrapper. `test_the_probe_leaves_no_tree_and_writes_no_checkout`
      shortens its limit in its timeout case alone.
    - **Pull-request reading limits.** In `tests/test_pr_reading.py`,
      `test_a_proposal_that_times_out_or_won_t_start_is_unknown` lowers its limit;
      `test_status_asks_once_an_interval` and `test_every_read_of_a_run_shares_one_limit` go no
      lower than 0.5 s. The latter's clock assertion gives way to the view count beside it. Each
      asserted `timed out after …s` is formatted from its limit. These names stay: another seed
      pins four of these tests to a real `gh`.

    Check: each test passes.

The whole change

21. R21. No test the base branch has is renamed or removed, and no test is merged. Check: the
    `checks.md` section *Every test is still there*. Every `def test_…` name that `git grep` finds
    under `tests/` at `$SDLC_BASE` must still be defined under `tests/`.
22. R22. No file under `scripts/` or `plugins/factory/scripts/` changes, and neither does
    `tests/conftest.py` or `check.sh`. Check: the `checks.md` section *No script changes* runs `git
    diff --quiet "$SDLC_BASE" -- scripts plugins/factory/scripts tests/conftest.py check.sh`.

## Design

**Part (a).** The mode already exists and is proven in `tests/test_train.py` and
`tests/test_land.py`. `in_process.in_process()` swaps three things:
- `factory._sdlc` for `sdlc_stand_in()`, which runs `sdlc.main()` under the argv, directory and
  environment the child would get, with `RESET`'s caches emptied;
- the train loop's two step runners;
- `subprocess.Popen` for `_Guarded`, which refuses a script process.

The seed and spike files take `factory` and `sdlc` from `tests/factory_helpers.py`. Those come
from the clone's own paths, so `factory.sdlc_path()` names the loaded `sdlc` module's file, which
`sdlc_stand_in()` requires. The autouse fixture is a copy of `test_land.py`'s, four lines in each
file. Putting it in `factory_helpers.py` would turn the mode on for every factory file at once.

Kept real (R2): the CLI tests start `factory.py` itself; the spike check's command starts `sdlc.py`
as the host's check would; `test_spike_runs_only_git_and_sdlc` replaces `Popen` itself, and the
mode's swap would hide what it counts. `test_open_seed_writes_the_approved_intent` keeps one whole
open through `uv run --script`. That way the seed path's process boundary is still proven in its own
file, not only by `test_autopilot_run_lands_a_seed_through_real_subprocesses`.

Edge cases the conversion meets:
- **The `factory_enabled` patch.** `_status_commands()` patches `sdlc.factory_enabled`. With the
  mode on, that patch would reach every later in-process `sdlc.py` call in the test, which a child
  would never see. So it is scoped to the `next_up()` call (`monkeypatch.context()`).
- **The fake `gh`.** In `test_nothing_public_before_the_yes`, `sdlc.py`'s `gh` calls now start
  from the test's process instead of a `uv` child. The fake `gh` is found the same way, through
  `PATH` as `host_env()` passes it.
- **A held ticket.** `test_status_shows_a_spikes_ticket` holds a queue ticket while `status`
  reads. The ticket lock is `flock`, which is per open file description, so `_ticket_alive()` sees
  it held from a second descriptor in the same process, as a child would. The test runs
  in-process. If the build finds otherwise, it joins the boundary set with that reason in the
  list's comment.

The tests R4 names call `in_process.in_process(monkeypatch, …)` in their own body, adding a
`monkeypatch` parameter where they lack one. Tune keeps its `tune` refusal and sends the rest to
`sdlc_stand_in()` without the guard, since `test_tune_prints_a_key_a_line_and_writes_nothing`
needs the real launcher in the same file.

`run_main()` (R6) exposes `_as_a_child()` plus `_exit()` for a caller that has no `_sdlc()` call to
stand in for. It is about eight lines, and `sdlc_stand_in()` and `_step()` stay as they are.

The boundary test (R3) filters on the text `real_processes` before it parses anything, so it reads
the few files that hold marks, not the whole suite.

**Part (b).** Each memo lives in the one file that needs it. There is no shared cache. In
`tests/test_skills.py`, `_bodies(source)` is cached per text, and `_function(source, name)` and
`_callers_of()` read from it. This turns a quadratic re-split into one split per source. The planted
cases pass a different text, so they get their own table. In `tests/test_modules.py`, `_tree` gets
`functools.cache` on the resolved path, and `_reach(path, via)` is a second cache over it. In
`tests/test_windows.py`, a cached `_parsed()` is keyed by resolved path for files and by text for
planted strings, and `_function()` takes `copy.deepcopy` of the one node it edits. In
`tests/lifecycles.py`, `all_functions()` caches its node dict and hands out `dict(…)`. Under xdist
each worker builds its own memo once. The trees are read-only by contract (R11's assertion guards
the one place that edited a node).

**Part (c).** The two "together" tests (R14) need a rendezvous. Wall-clock overlap inside a one
second sleep is what fails on a busy machine. The stand-in already writes a started marker for
`block`, and `meet` is the same idea for N sessions. `MEET_WITHIN` is short, on the order of 30 s.
On the healthy path it never runs out, since both sessions are up at once. On a fault it fails the
test well before `STARTED_WITHIN`'s 120 s.

The stop rewrite (R17) is what makes a short `STOP_POLL` safe. With the request written by the child
after its first line, the first poll can no longer arrive before anything was streamed.

The slot-wait values (R18) keep the grace: 0.26 s past a 0.02 s poll keeps every admission inside
the grace meaning what it means now, at about half the wait.

The static budget (R16) reads CPU time. A set made slow by waiting would no longer show there, but
`offenders()` already refuses a test in the set that takes a fixture, which is how a wait would get
in.

**What rounds this pulls in.** The change edits `tests/in_process.py`, `tests/train_driver.py`,
`tests/test_train.py` and `tests/test_land.py`, so `tests/round_gate.py` brings those files' slow
tests into every round. It edits `pyproject.toml`, which `tests/impact_gate.py` lists, so a round
narrows nothing.

## Contracts touched

- **Script dependencies** (`tests/test_adoption.py` runs `new` to `close` through `uv run
  --script`): untouched. Its 108 `uv` children stay, and no test of that file changes.
- **The scripts run on Windows / `portable` tests**:
  - `tests/test_evals.py`, `tests/test_acceptance.py`, `tests/test_retro.py`'s
    `test_none_reason_returns_quickly_on_many_equals_tokens`, the first stop test and parts of
    `tests/test_windows.py` run on CI's Windows job.
  - `run_main()` and `_as_a_child()` use nothing platform-bound.
  - A memo keys on the resolved path or the text, never a string of a path.
  - The stop test's child writes the request with `encoding="utf-8"`.
  - Any new text read or write in a portable test names its encoding, which
    `test_every_portable_test_names_its_encoding` checks.
- **Only the named steps push**: AGENTS.md cites `test_only_the_named_steps_push`, and
  `tests/test_sdlc.py` cites `test_the_push_guard_reaches_closing_py`. Both names and every
  assertion stay (R9). R9 only adds an assertion.
- **Tests load `scripts/sdlc.py` by path with `importlib`**: unchanged. `in_process.py` still loads
  no script itself.
- **`tests/in_process.py`'s refusal and its cache reset**: `_Guarded`, `_as_a_child()`'s refusal
  under a held `_main_lock()`, `RESET` and `test_every_module_cache_is_reset_or_named` stay as they
  are. That test only computes once (R7).
- **A red train tip is rerun by test id, and none collected is a pass**: no test is renamed (R21).
  Where a test gains a parameter (`monkeypatch`), its id is unchanged.
- **`tests/test_suite_shape.py`**: a converted test that stops using `capsys`, `monkeypatch` or
  `tmp_path` drops it from its signature in the same edit.
- **The static set**: no id in `tests/static_gate.py`'s `STATIC` changes. The comment on `BUDGET_S`
  changes to say CPU time (R16).
- **No script changes; Mechanism vs. policy**: nothing under `scripts/` or
  `plugins/factory/scripts/` changes (R22). Every patched constant (`SLOT_*`, `STOP_POLL`,
  `SETUP_TIMEOUT`, `_communicate_whole`) is patched in a test. If any piece is found to need a
  seam in a script, that piece leaves this change.
- **Design rule** (a prescription needs a why): this change adds no prose telling a model what to
  do, and no step.
- **Nothing local**: the spec and the tests name no host and no path on this machine. The research
  is cited by its folder in the repo, which git ignores.

## Alternatives rejected

- **One parsed-tree cache shared by every test file**, through `tests/conftest.py`. Every gate reads
  `conftest.py`, so it would widen every round. A node edited in one file would also corrupt
  another's reading. The skeptics refused it, and each file's own memo gets the saving.
- **Deleting the five wrapper tests in `tests/test_modules.py`**, or merging
  `test_accept_times_out` into `test_a_timed_out_checks_output_is_text`. The intent rules out any
  deletion or merge. Each carries a requirement id by its own name, and with the memo they cost
  almost nothing.
- **`sdlc_stand_in()` for `tests/test_evals.py` instead of a helper.** It would work, since its
  environment also drops `VIRTUAL_ENV`. But it would bring the factory's call contract
  (`sdlc_path()`'s version check, `UNSET_FOR_SDLC`) into core's evals tests. It also gives no way to
  run `factory.main()` for `test_factory_agent.py`, where calling `factory._parser()` directly would
  test the parser and skip `main()`. One small `run_main()` serves both.
- **The subtraction: a seam in `sdlc.py` or `factory.py`.** For example, a launcher the tests swap,
  or a cached parse in the scripts. It might save more, but the intent forbids touching a script,
  and the in-process mode already stands in at the boundary the scripts have.
- **Removing a bound on time with nothing in its place**, or shortening every check's limit. The
  first leaves a hang unseen. The second makes what a longer limit lets finish unproven. Each bound
  gets a signal (R15–R17), and two acceptance tests keep a real limit (R20).
- **`SLOT_GRACE` at 0, a fixed dict for `config`, a stand-in raising `TimeoutExpired`,
  `PROBE_TIMEOUT` lowered in all four probe cases, a shared `PR_TIMEOUT` under 0.5 s, shorter
  margins where the waiter is a child process** (`test_the_hand_gate_waits_its_turn`,
  `test_memory_pressure_holds_the_head_of_the_queue`, and two in `tests/test_factory_gate.py`). The
  skeptics refused each: each would either change what an admission means, skip the real kill
  path, or race a child whose stderr is read only at `communicate`.
- **Shortening `tests/test_autopilot.py`'s 0.05 s step sleep.** A shorter sleep narrows the window
  in which a step wrongly running at the same time would be seen. It would save half a second.
- **`tests/test_resolve.py` in-process.** The file is `portable`, its docstring says it runs as the
  skills do, and two of its three cases need `uv`.
- **`tests/test_adoption.py` in-process, even its `master` legs.** An invariant owes its real runs.
- **Emptying fewer caches before an in-process `sdlc.py` call.** That would reverse 385 R7, which
  `test_every_module_cache_is_reset_or_named` pins.
- **Shared scratch repos across tests**: declined twice before (416, 467).
- **`test_the_loop_runs_a_pairs_steps_in_one_group` half in-process.** It needs plumbing that
  doesn't exist, and it is the only `train --run` over a pair, so it stays real with a rendezvous.
- **The "compiled at every launch" findings.** Nobody timed a compile, and the fix moves code out
  of the files the skills and invariants name.

## Verification

The gate, the boundary set and the Windows subset:

```bash
./check.sh                                                     # green: ruff, format, static, pytest, validate
uv run --group dev pytest -q -m real_processes                 # the boundary set alone: 18 + R2's 5, all pass
uv run --group dev pytest -q -m portable                       # what CI's Windows job runs: all pass
uv run --group dev pytest -q tests/test_factory_seed.py tests/test_factory_spike.py tests/test_land.py::test_the_boundary_set_is_named
uv run --group dev pytest -q tests/test_skills.py -k push      # the eight push-guard runs pass
```

What a healthy run looks like: no `InProcessRefused` anywhere, `REAL_PROCESS_TESTS` past 18, and no
test id missing (R21's section).

The person's, run by hand:

- **Re-measure.** On a quiet machine, all cores, run the full suite as the baseline was run:
  `-p spawnprof`, with `PYTHONPATH` naming `.sdlc/reports/test-speed-2026-12-29/data` in the main
  checkout and `SPAWNPROF_DIR` an output folder. Compare with that folder's `data/spawn_rows.json`.
  Healthy:
  - `uv` children fall from 827 by about 650, less what R2's kept tests start;
  - `tests/test_factory_seed.py` falls from 475 children and 196.3 s, `tests/test_factory_spike.py`
    from 73 and 39.9 s, and the marshal test from 18.59 s;
  - own-CPU seconds fall in `tests/test_modules.py` (49.1), `tests/test_windows.py` (18.6) and the
    two push-guard tests (about 16.6);
  - `test_a_check_out_of_time_is_recorded_as_timed_out`, `test_each_kind_of_step_waits_for_its_weight`
    and `test_a_waiting_ticket_names_its_cause` fall from 10.78 s, 7.24 s and 6.25 s.
- **Under load.** Run the touched tests several times beside a full suite
  (`uv run --group dev pytest -q -n auto --dist worksteal` in another shell) and see none red.
- **Seeded faults.** Each converted file still fails on one fault planted in the seed path (for
  example, `open-seed` writing the wrong heading). Each rendezvous fails when its sessions are
  forced to start one after another (for example, `[machine] slots = 1` in the test's host).
- **Remote.** After the next full remote run, compare the per-file seconds the runners keep with
  the baseline's `data/files.tsv`: 192.7, 33.2, 64.5, 26.5, 20.7 and 70.6 for the seed, spike,
  modules, windows, skills and machine files.
- **After landing**, rebuild the impact map by hand (`uv run --group dev --with coverage python
  tests/impact_map.py build`).

