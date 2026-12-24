DECISION: READY

**Why:** All seven review reports pass in round 1 with no CHANGE, and the gate is green on attempt 2 after a one-line test-harness fix. Each shape in the intent's Outcome is quoted and tested, the board reads remotes by the tracker's rule, and both defaults are answered by the intent and the code.

**Open items**
- None. No reviewer raised a CHANGE; the remaining points are nits and notes.

**Decisions to confirm**
- SETTLED: D1: the intent's Approach allows reaching the tracker as 536 does, and *Adds or removes* asks for the tracker's one rule to replace the board's copy. `_issue_base()` calls `issues_url()` only where `ids_mode()` is `github`, and the code, test and behaviour reviews found it holds.
- SETTLED: D2: the intent's Outcome makes a test per shape the proof and asks for no manual check, and its Constraint says an extra pair of backticks is the cheap mistake, so the shapes are right to quote whether or not GitHub would act on them.

**What the person should see at the landing**
- SHOWN: GitHub's own reading of the new shapes is untried, and nothing was sent to GitHub — the tests show what `defused()` quotes, not what GitHub would close.
- SHOWN: `fixes [the bug](<issue URL>)` is now sent with the URL in backticks, so that link in a pull request probably won't open the issue — the intent asks for this.
- SHOWN: a remote on a host such as `notgithub.com` used to link to GitHub's `o/r` and now has no link — a visible change on the board, recorded in `notes.md`.

**For the person at ship**
- Look first at `CLOSING_PAIR_RE` and the fixed-point loop in `defused()` in `scripts/trackers/github.py`, a sensitive path.
- `issues_url(url)` is a new optional tracker method, documented in `docs/CONTRIBUTING.md` (*Writing a tracker*). It follows the intent's Approach, which has the board reach the tracker.
- The board keeps each remote's answer until it restarts. That covers an edit to `~/.ssh/config`, and also an `ssh -G` that times out once, which leaves no link until then.

- IMPACT: patch — more closing-keyword shapes are quoted and the board links issues through an SSH alias, with nothing for a host to do differently.

- UNDONE: A task list's box between the marker and the reference (`Fixes:\n- [ ] #12`) is still sent unquoted: the intent names list markers alone. Not tried on GitHub either. → nit: scripts/trackers/github.py: Quote a reference after a closing keyword and a task-list box {robustness S med}
