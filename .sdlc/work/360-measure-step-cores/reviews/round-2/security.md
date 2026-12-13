I've finished the round-2 review: no security findings, so the verdict is a pass.

VERDICT: PASS

## Notes

**Trust boundaries.** This round's rework changed one docstring in `factory.py` (`cmd_check()`), plus tests and docs. It adds no new input, write path or command. The round-1 boundary analysis still holds:
- **Trailers can't be injected.** A step name a builder forges in `runs/machine-use.jsonl` passes through `_word()` before it reaches an `Sdlc-Use` trailer, and every other field is a validated number.
- **Forged rows can't steer anything.** The use record is only a measure: it decides no verdict, admission or weight.
- **Measuring can't stop or hide a step.** Any failure to measure writes no row and lets the step run on.
- **Nothing new is written outside the change.** `_use_end()` still writes only into a `runs/` folder that already exists.

**Kept changes from last round.** The rework made all six:
- **The portable test** (`tests/test_machine.py:1366`, both entries): its "with the accounting, a row" control now uses `_fake_resource` with two `_Usage` readings, so it no longer depends on the real `resource` module and holds on Windows.
- **R6's slot check** (`tests/test_machine.py:1405`): `_every_slot_free(root, 6)` now runs after both halves of the test. It takes every slot of the 6-slot pool, so a leaked slot fails it.
- **R3, an exception leaving the block** (`tests/test_machine.py:1328`): the new `test_a_step_that_raises_is_still_measured` runs on the pooled path and on the `need == 0` path. It raises inside `machine_slots(..., record=...)` under `pytest.raises` and asserts one row. The builder reports that taking out the no-pool path's `try/finally` made its case fail.
- **README line 352**: it now reads "Every step with a change folder, whether it waited or not, also adds a row…".
- **REFERENCE.md line 2179 and the README**: both now say a `check` on a change built by hand leaves its folder as it was, unless it had to wait for the machine, when its wait row has already made `runs/`.

**Still open from round 1:**
- NIT: scripts/factory_records.py:2030: `_number()` accepts `inf` and `nan`. Forged rows then give `nan` figures in the retrospective. Close is fine, because `_use_lines()` catches the error. Requiring `math.isfinite(value)` would fix it {robustness S low}
- The `_record_write(..., append=True)` symlink-follow issue I filed last round as PREEXISTING still stands. It is outside this change.

**What I checked and ran.** I read the round-2 builder report, `decisions.md`, the round-2 gate record (PASS, scope round, exit 0) and the `factory.py` diff. I also read the reworked tests (`tests/test_machine.py` lines 1355–1447) and the edited parts of `plugins/factory/README.md` and `docs/REFERENCE.md`. I ran only read-only commands (`git status`, `git diff`, `grep`, `sed`) and did not run the gate.
