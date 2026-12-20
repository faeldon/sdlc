VERDICT: PASS

## Notes
- This round adds the leak scan to every landing gate (`gate --land`). I walked the diff against the builder's report and found no defect. I did not run any tests; I relied on the builder's evidence.
- A hit makes the gate red with `Exit: leak` before any slot is taken. `_gate_step()` skips both the reuse lookup and the `land_rest` lookup when the scan finds a leak, so a leak can't be hidden by a reused PASS or a remainder run.
- `_train_gate()` never reuses a full-scope gate while a leak is present. For a round-scope gate it names the rest step, and `gate --land` then recomputes the leaks and goes red anyway, so no path reuses past a leak.
- `leak_lines()` scans each live change from the train's start up to the gated prefix. Every earlier change is read in its own worktree, and the gated change uses `folder` directly. A leak under the tip therefore reddens the tip, and the bisection ejects the change that holds it.
- It reuses `forbidden_lines()` instead of adding a second scanner. The output names only `<change>/<path>:<line>` and never quotes the text.
- The tests cover the three ways a landing gate can run: reuse, `land_rest` and `check`. They also cover a leak under the tip in a train of two. The home path in the fixture is split so the test file holds no refused line. The builder reports that all four tests failed before the code went in.
- The `leak_lines` pin is in `tests/test_modules.py`.
- The two gaps the builder lists (a host with no `[commands] check`, and text written between the gate and close) are stated in `plan.md`. I accept them.
- NIT: plugins/factory/scripts/factory.py:8290: re-indenting the whole run block under `else:` makes the diff large. Pulling the run into a helper would keep `_gate_step()` flatter. {refactor M low}
