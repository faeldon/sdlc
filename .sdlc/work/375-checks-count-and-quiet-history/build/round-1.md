I built all three outcomes. The change is left uncommitted in the worktree for you to review at the landing. The suite tests and both `checks.md` checks pass; the gate's result will be in `build/round-1.gate.md`.

**Slices built**
1. **History floor.** There's a new constant `HISTORY_MIN_WALL = 2.0` next to `HISTORY_MIN` in `factory.py`. `_use_end()` now adds a row to `MACHINE_HISTORY` only when `wall >= HISTORY_MIN_WALL`; before, any `wall > 0` counted. The `MACHINE_USE` row is written as before, and its docstring now mentions the floor. The factory README's machine-history paragraph says a block that held under 2 seconds adds no row.
2. **Prompts.**
   - **`reviewer-code.md`:** its Correctness pass and its verdict rule now carry `guide/review.md`'s exception: a requirement counts as covered when only a revert could fail it and `checks.md` holds the check that proves it, and the reviewer never asks for a suite test in that case.
   - **`approver.md`:** both places that said "a requirement with no test" now say "with neither a test that would fail without it nor a `checks.md` check that proves it (only a revert could fail it)". A new sentence adds that a sound `checks.md` section means no look and no ESCALATE on that ground.

**Tests added or changed** (in `tests/test_machine.py` unless named)
- **`test_a_block_under_the_floor_adds_no_history_row`:** a 0.05 s block adds no history row, while blocks of 2 s (at the floor) and 60 s do. All three still write their `MACHINE_USE` rows. It failed first because the constant didn't exist yet.
- **`test_instant_blocks_leave_the_measured_cores_as_they_were`:** seeds a gate's history at 6.0 cores, then runs 20 instant blocks; `measured_cores()` stays at 6.0. It failed first with 0.0, which is the bug this change fixes.
- **`test_a_history_that_cannot_be_written_never_stops_a_step`:** with the floor in place, this test's instant block would never have tried the history write it is meant to fail, so it would pass without testing anything. It now holds the block for 10 s and also asserts the write was attempted.
- **`tests/test_skills.py`:**
  - `test_the_approver_raises_a_look_only_for_what_no_one_approved` pinned the old "requirement with no test" wording, so it now pins the new wording.
  - `reviewer-code.md` can run shell commands and now mentions `checks.md`, so `test_no_agent_but_the_builder_runs_checks` requires the prompt to say it never runs a `checks.md` section. I added that sentence and listed `reviewer-code` in `NEVER_RUNS_CHECKS`.
- **`checks.md`:** two sections cover the wording of the two prompts, which only a revert could break. I ran both and both passed.

**Named runs**
- The 7 history and measure tests in `test_machine.py` pass.
- `test_skills.py` and `test_factory_docs.py`: 553 passed.
- `ruff check` and `ruff format --check` are clean on the three changed Python files.
- A wider run of `test_machine`, `test_skills`, `test_factory_docs` and `test_hand_gate` passed (979, exit 0). It went to the background after the 120 s timeout, so it isn't cited below.

**`plan.md`:** written before the code. I added the two `test_skills.py` changes, which I only found while building.

**`notes.md`:** nothing left.

- DECISION: [default] Set the history floor `HISTORY_MIN_WALL` at 2.0 seconds? Going ahead with 2.0 unless told otherwise.
  - OPTION: 2.0 s — well above a command that never starts (milliseconds, or under a second for `uv` to start up), and under the shortest real step (a quick `check`, several seconds)
  - OPTION: 1.0 s — keeps more short real steps, but a slow failed start can still get past it
  - OPTION: 5.0 s — safest against failed starts, but may drop real quick checks from the history
  - WHY: the history rows store only cores, not wall time, so I had nothing measured to set it from; 2 s sits between the two cases the intent describes

## Evidence

$ uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written or adds_to_the_machine_history or trim_keeps or measured_cores" && uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_skills.py
$ tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-code.md | grep -qF "unless only a revert could fail it and the change's \`checks.md\` holds the check that proves it: then it is covered, and you never ask for a suite test for it" && tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-code.md | grep -qF 'Required one (a requirement with no code, or with neither a test that would fail without it nor a `checks.md` check that proves it (only a revert could fail it)'
$ test "$(tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -oF 'a requirement with neither a test that would fail without it nor a `checks.md` check that proves it (only a revert could fail it)' | wc -l | tr -d ' ')" = 2 && tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A requirement a sound `checks.md` section proves has its test: no look and no ESCALATE on that ground.' && ! tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'a requirement with no test'
