# 303 round 3: the missing assertion added, D5 built, D4 kept as built

I built round 3 from `decision-1.md`. D4 needed no code change. The approver's missing test assertion is in. D5 is now built: when a held build stops and the build skill asks its question again, the earlier yes is used up first. All 47 hold and release tests pass by name. The round's three named tests pass when run unpiped, and lint and format are clean.

**D4 (decided: keep D1 as built).** Nothing changed in the code. The run digest still reads the base branch's `factory.toml`, and `start` offers the approving answer whatever the checkout's run fields say. `plan.md` now says this.

**The approver's missing assertion.** In `test_the_run_fields_are_the_run_start_names`:
- The host's base branch now sets a gate, `[commands] check = "make check"`, beside its sensitive list.
- The expected digest is computed with that gate.
- Before the sensitive list changes, `cmd_hold(tree, "008", "288", "build", run)` must exit 0 and approve `build`.
- The list then changes with the gate kept, and the later refusal assertions still pass with the record in place.
- I saw the new assertion fail when `cmd_hold` hashed `None` in place of the gate, then put the code back.

**D5 (decided: a stop that leads to a question uses up the yes).**
- **Behaviour:** when a held build's approved run doesn't start (`released.starts` false) and `start` refuses nothing, `cmd_start()` now adds `RELEASED: <stamp>` to `runs/held.md` before the question is asked. The stamp also appears in the output as `released.voided`. Whatever the person answers then is the answer that counts, and a cause that clears later starts nothing.
- **Under autopilot:** it never writes.
- **Code:** the write is a new function, `spend_hold()`, which `hold --release` now uses too. Because it reuses the existing `RELEASED:` line, every reader stays as it is, including the copy in `factory_records.py` that a test pins.
- **Docs:** the build skill and the README's paragraph and `runs/held.md` row say the yes is used up before that question. `test_the_build_skill_waits_out_a_hold_in_the_open` pins both.
- **New test:** `test_a_stop_that_asks_spends_the_yes` proves four things:
  - A hold that starts is left for `--release` to use up.
  - Under autopilot, `start` writes nothing.
  - A stop where the gate or factory config changed records `RELEASED:`, vouched for by the records ledger, and `released.voided` names it.
  - Once the cause is reverted, `start` reports `released: null`, so nothing starts.
- **Red first:** before the code, it failed with `KeyError: 'voided'`.

**One choice for you at ship:** `start` writes before the question is asked, and only to take approval away. That includes someone running `/sdlc-factory:build NNN` while the hold is still waiting: that also asks the question, so it uses up the yes too. Answering `yes, build once … land` again writes a fresh approving record.

**`plan.md`:** it records D5's build and D4 kept as built among the departures from the spec's Design, and the Tests table names the new test against R6/D5. `notes.md` is unchanged.

**Not cited below:** I also ran the affected test files together (1670 passed, 30 skipped), but that run was piped through `tail`, so it is not a citable result. The gate will run the whole suite.

- BUILT: D5: `cmd_start()` uses up an approving hold's yes through `spend_hold()` when `released.starts` is false and a question follows, and names the stamp as `released.voided`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory.py::test_the_run_fields_are_the_run_start_names tests/test_factory.py::test_a_stop_that_asks_spends_the_yes tests/test_factory.py::test_the_build_skill_waits_out_a_hold_in_the_open
$ uv run --group dev pytest -q -n 6 tests/test_factory.py -k "hold or released or release or run_fields or stop_that_asks or held"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
