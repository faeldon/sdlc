I've fixed both kept changes from round 2, and the full gate passed (remote run 51891318527, plus both plugin validations). Everything is left uncommitted. I've rerun the test commands without a pipe, and both pass.

## Kept changes

- **C1 (security): the filer could clear `filed` by closing their own issue.** Fixed in two places:
  - **`preflight` now errs towards the `issue` signal.** When a change's own issue isn't open in the register, `filed_by_someone()` now answers "can't tell" (None) instead of "not filed" (False). If that change takes a seed (its intent has `idea:` or `fixes:`), `_closes_report()` turns that into `filed_unread`: "#N isn't open in the register, so whether someone filed it can't be told". The landing already counts `filed_unread` as an `issue` signal.
  - **A change opened by hand now gets its own number in the records ledger while the issue can still be read.** The new `factory.record_filed_issue(root, folder)` asks `sdlc.py closes` about the change. When it reports `filed`, the number goes in the ledger through `record_own_issue()`, once only. It runs only for a change that takes a seed, with the register on issues, whose number the ledger doesn't hold yet. It is called right after `record_closes()` in `start` and in the agent path, so autopilot runs are covered too. A ledger it can't write to refuses the run, the same as `record_closes()`.
- **C2 (docs): the `filed` sentence in REFERENCE was wrong.** I rewrote the end of the *Issues people file* paragraph in `docs/REFERENCE.md`. It now says:
  - the member's entry decides `filed`, so a filer editing their body can't clear it;
  - the body's `<!-- sdlc:filed -->` line only adds to it;
  - `preflight` reports `filed_unread` with its reason when the register can't be read, or when a change takes a seed and its own issue isn't open;
  - the ledger records the number at `open-seed` or autopilot's opening, and at `start` or the first agent run for a change opened by hand.

  The ledger paragraph in `plugins/factory/README.md` now says the same.

## Tests added, and the broken run for each

- **`test_a_closed_own_issue_is_filed_unread`** (`test_register_github.py`): issue #10 is closed after a change takes it, and the change must get `filed_unread`; a plain change must get neither field. The test writes `idea:` into the intent the way `/sdlc:intent` does, because `new --seed` doesn't write it. It went red on its assertion, with no `filed_unread` in the output, in two breaks:
  - with the `filed_unread` branch turned off;
  - with `filed_by_someone()` answering False for an issue it can't see.
- **`test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal`** (`test_register_github.py`): `start` records `[10]` in the ledger, only once, and after #10 is closed the landing still carries `issue`. It went red with `None == '[10]'` in two breaks:
  - with `record_filed_issue` returning before it records;
  - with the call taken out of `start`.

  I first put this test in `test_land.py`, and the first full gate went red. `test_round_gate.py::test_every_load_of_a_left_out_file_is_named` requires every module `test_land.py` loads to be one of its round-gate triggers, and my test loaded `test_register_github`. I moved the test into `test_register_github.py` and checked again that it goes red there.
- **`test_an_agent_run_records_a_filed_own_issue_without_start`** (`test_factory_decisions.py`): an agent run calls `record_filed_issue` on the change. It went red with `[] == ['008-reopen-drafts']` with the agent path's call taken out.

Every break was put back with Edit, and each test passed again afterwards.

## Runs

- The round's named tests, the round-gate test included: 6 passed.
- The register, land, round-gate and factory-decisions test files: 661 passed. Before the move, the eight touched test files: 1308 passed.
- Ruff: clean. `accept 585`: all 4 checks pass. `vet --strict`: 0 problems.

**plan.md:** a new "Round 2's rework" section, and the R11 test list now names the three new tests and says why one of them sits in `test_register_github.py`. **notes.md:** unchanged, still one unticked item about Windows line endings.

One low-severity point from the round-2 review was dropped, not kept, so I didn't touch it: a run that stops partway through adoption could leave a seed id taken.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal tests/test_factory_decisions.py::test_an_agent_run_records_a_filed_own_issue_without_start tests/test_factory_decisions.py::test_an_agent_run_records_closes_without_start tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named
$ uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_land.py tests/test_round_gate.py tests/test_factory_decisions.py
$ uv run --group dev ruff check scripts plugins tests
$ uv run --group dev ruff format --check scripts plugins tests
$ uv run --quiet --script scripts/sdlc.py vet --strict
$ uv run --quiet --script scripts/sdlc.py accept 585
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
```
