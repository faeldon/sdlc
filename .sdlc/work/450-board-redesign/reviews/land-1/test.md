VERDICT: PASS

I reviewed the landing diff, `fabe36c...HEAD`. The resolution keeps both sides' behaviour, and the tests I checked can fail without it.

- **Gate:** `build/land-1.gate.md` records `GATE: PASS`, attempt 1, `./check.sh` exit 0, 480.5 s. I didn't run the gate or any other test.
- **Landing's own run:** `build/land-1.md` reports `tests/test_board.py` and `tests/test_modules.py` at 633 passed, 68 skipped.
- **Resolved parts that are tested:**
  - The render key `[st.changes, drafts, reg, deploys], shownAs` is pinned at `tests/test_board.py:2211`.
  - 448's deploy state and card are covered by `test_the_state_and_page_carry_each_open_deploy` (`tests/test_board.py:4863`). It also asserts that `owed` feeds Needs you.
  - 449's CPU strip test was updated for the `Machine` heading text.
- **Other tests:** I didn't read or run `tests/test_board_browser.py`, apart from one grep of it for deploy references. The code's `[st.changes, drafts, reg, deploys]` is the render key at `scripts/board.html:1116`.

## Notes
- NIT: scripts/board.html:1131: The landing's own addition of deploys to `inColumn`, which sets the header state-link counts and the "in flow" count, has no test. Dropping `...(key === "needs-you" ? deploys : [])` would pass every test I found. Add an assertion that the Needs you link's count includes an open deploy, either as a script-text check or in the browser test with a deploy fixture. {tests S med}
- NIT: tests/test_board_browser.py: The browser tests never render a deploy card, so `deployCard` and the `.cards` wrapper are checked only by script-text greps. A fixture with an owed deploy would show whether the card renders inside the redesigned column. {tests M low}
- `checks.md`: I read the change folder's `checks.md` listing but not its contents, and I ran none of its checks. I have no expectation to record for any of them.
