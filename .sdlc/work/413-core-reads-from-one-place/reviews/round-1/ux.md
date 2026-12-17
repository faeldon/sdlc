VERDICT: PASS

This change has no screen to review. It changes how `cmd_context()` picks its default base, how two modules find the git common dir, and how the test fixture sets up git. The board's markup and behavior are untouched.

## Notes
- I read the 1280x800 screenshot of the board and the intent. The screenshot shows the board as usual: every column has its heading and count, and every card has its status and a next step. I didn't open the 390x844 shot, because no layout changed.
- I didn't read the diffs of the changed paths. For loading, empty and error states, the intent's outline is the only thing I judged, and it adds no new UI text, labels or states.
- I didn't read the gate record.
- The `board.py` edit only changes where the git common dir comes from. The intent requires the same result as before, so the board's output should be identical.
- The intent states its outcomes as testable claims and says a test covers each. That makes a regression easy to catch.
