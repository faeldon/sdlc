VERDICT: PASS

I made no `CHANGE` findings. I read the diff and the gate record, and I ran no tests myself.

## Notes
- **Gate record:** `build/patch-1.gate.md` is `GATE: PASS` at `Scope: round`, with `Exit: 0` and `Tree: unchanged`. I did not run the gate.
- **What D6 asks for:**
  - Every landing gate scans the change folders before it runs anything. A hit gives a red gate with `Exit: leak`, and no slot is taken.
  - `_train_gate()` also never reuses a full-scope gate while a leak is present.
  - A `land_rest` or round-scope gate goes through `gate --land`, which scans first. That is why `_train_gate()` checks only the full-scope case.
- **`test_a_leak_in_the_folder_is_a_red_landing_gate`** runs three ways: a reused round gate, `land_rest`, and a plain `check`. In each, a home path is added to `notes.md` after the round gate. Each run asserts these things:
  - The change is ejected and not closed.
  - The record says `GATE: FAIL` and `Exit: leak`.
  - The record names `<change>/notes.md:1` without quoting the text.
  - There is no `Scope:` or `Reused:` line, and no reuse is reported.
  - The check's own output never appears.
  - Each of these would fail if the scan were removed, so none can pass by accident.
- **`test_a_leak_under_the_tip_ejects_the_change_that_holds_it`:** a leak in the first change of a train of two turns the tip red. The bisection ejects the first change, and the second lands. This covers the scan reading the folders of the changes stacked under the tip, each from its own worktree.
- **The test data** is split (`"/Users/" + "someone"`), so the test file holds no leak itself. The builder's report says the four test cases failed before the code went in.
- **The module pin:** `leak_lines` is added to `LANDING_NAMES` in `tests/test_modules.py`.
- **Not tested:** a `.sdlc/terms.local` term hit and a bare change-number hit. Both go through the existing `forbidden_lines()` and its own tests, so I don't count this as a gap.
- **Not tested:** a leak in the third or later change of a stacked train. The two-change test shows the stacking works, so I don't count this either.
- **`checks.md`:** the patch round changed no check, so I have nothing new to judge there.
- **Tests I ran:** none. The gate's record is the evidence. The builder's report says it ran the new tests (4 passed and 1 passed) and that the full `factory.py check 484` passed with 7364 passed and 69 skipped.

- NIT: plugins/factory/scripts/factory.py:8293: the leak branch of `_gate_step()` re-indents the whole run block (about 40 lines), which makes the diff hard to review. A small helper for the leak case, or an early return, would be a smaller change {refactor M low}
