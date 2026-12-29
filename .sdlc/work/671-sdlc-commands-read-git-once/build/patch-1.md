I changed nothing in this patch round. Nothing in 671 that I can test causes the landing gate's five failures: every one passes on this change's tree, both on its own and with its whole file. So there is no `- FIXED:` line.

**What the gate shows.** `land-1.gate.md` records `./check.sh` failing with exit 1 (5 failed, 11339 passed). The four browser failures all failed the same way. Each timed out after 120 s with `Locator.wait_for: Timeout 120000ms exceeded`, waiting for the board page's first column (`#col-needs-you`) to appear. No assertion about what the board shows failed. The run took 2042 s; this change's own round gate took 700 s. It fell back to this machine because "the remote gate's budget of 900s is spent". A board page that never appears within two minutes fits a loaded machine better than a code fault. The gate kept only the last 80 lines of output, so the `test_adoption` failure's error isn't in the record. I can't say why it failed there, only that it passes here.

**What I ran, on this change's tree, one worker:**
- `test_a_round_that_sent_work_back_reads_amber` alone: 1 passed.
- `test_the_drawer_holds_focus_and_returns_it_to_its_card`, `test_a_machine_wait_shows_on_its_card`, `test_the_seeds_drawer_filters_from_the_left` and `test_adoption.py::test_the_plugins_own_close_runs_mains_code_then_the_merged_code` together: 4 passed.
- `tests/test_board_browser.py` and `tests/test_adoption.py` whole: 49 passed.

**What I couldn't check.** The gate ran on the stack up to this change, which may include changes below 671. Seeing the stacked tree would take git commands, which this round rules out, so I can't rule out a clash between 671 and a change below it. These five tests also aren't ones this change's diff reaches: the board's `state()` asks git less but answers the same, and its own tests passed in round 1. Running the gate again when the machine is less loaded, or with the remote budget restored, should tell a slow machine apart from a fault in the stack.

## Evidence

- `cat .sdlc/work/671-sdlc-commands-read-git-once/build/land-1.gate.md`: Verdict FAIL, `./check.sh`, the remote budget spent, 2042.3 s. The five failures are listed in its summary; the four browser ones show `Locator.wait_for: Timeout 120000ms exceeded … waiting for locator("#col-needs-you")`.
- `uv run --group dev pytest -q -x "tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber"`: 1 passed in 3.72 s.
- `uv run --group dev pytest -q` on the other four failing tests by name: 4 passed in 16.75 s.
- `uv run --group dev pytest -q tests/test_board_browser.py tests/test_adoption.py`: 49 passed in 120.23 s.
- `build/land-accept.md`: both acceptance checks passed on attempt 2.
