DECISION: READY

**Why:** All seven reviewers passed in round 1, and the gate is green (`./check.sh --round`, 7330 passed). R1–R10 are each covered by a test or a `checks.md` section. The security review compared every moved name with its old definition. The only differences are the nine pairs in `KEPT_APART` and three that differ in form but not in value. Two notes items are left, both minor, and they are dispositioned below. This is round 1 and nothing is open or contested.

**Open items:**
- None. The reviewers' NITs are minor and listed under the undone items or SHOWN:
  - The stale "core's copy" docstrings (code and docs).
  - The `_bare()` multi-target assignment (test).
  - `run_records.py` as a `[review] sensitive` candidate (security).
  - Two overlong doc lines (docs).

**Decisions to confirm:** There is no `decisions.md` ledger for this change and no open default.

- SHOWN: every factory command now needs the `sdlc` of its own version beside it. `factory.py` loads `run_records.py` before any command runs. Without a matching `sdlc` it prints `factory.py can't read a run's records: <why>` and exits 1, where before only the landing steps needed it. The spec (R3, R4) states this and the person approved it. It is shown here so the yes records it as seen.
- SHOWN: the security reviewer suggests adding `scripts/run_records.py` to `[review] sensitive`. `held_approves()` and `ledger_line()` now live there, and both scripts read them to decide whether a build question or a landing can approve itself. That is a config choice for a later change, not a reason to block this one.
- SHOWN: the reviewers did not run the greps behind R9 and R10. The code reviewer says `git log --follow` can't run until the change is committed.
- SHOWN: the UI review had only the light theme to look at.

- PERSON: before landing, optionally run `uv run --group dev pytest -q -m portable tests/test_modules.py`. The test reviewer couldn't confirm that `test_the_factory_refuses_without_its_own_sdlc` is marked `portable`, and CI's Windows job runs only marked tests.

**For the person at ship:**
- Start with `scripts/run_records.py` (renamed from `factory_records.py`, definitions AST-equal to the old file).
- Then read the loader in `plugins/factory/scripts/factory.py` and its refusal path.
- Then read `tests/test_modules.py`: `test_run_records_is_pure_and_loaded_twice`, `test_no_record_reader_is_defined_twice` and `test_every_bound_record_name_exists`.
- The nine `KEPT_APART` pairs record which readers still differ.
- The contract change to `sdlc_path()` is the one the spec already names, as approved in spec R3 and R4.

- IMPACT: patch — the records are read by one shared module, the formats are unchanged and hosts see no change. The one visible difference is the factory's clear refusal when its own `sdlc` version is missing.

- UNDONE: Some test docstrings still describe a moved name as "core's copy" of the factory's (for example in `tests/test_board.py` and `tests/test_gate_queue.py`'s module docstring). The tests are right; only their prose is stale. A sweep of those docstrings is its own small change. → nit: tests/test_board.py, tests/test_gate_queue.py, tests/test_modules.py: Reword test docstrings that call a moved name "core's copy" {docs S low}
- UNDONE: The nine `KEPT_APART` pairs are candidates to merge, each a change of its own, since merging one changes a reader's fields (spec Boundaries: asks first). → seed: Merge the `KEPT_APART` record-reader pairs, one change per pair
