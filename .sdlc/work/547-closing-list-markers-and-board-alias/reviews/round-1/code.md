VERDICT: PASS

No Critical or Required findings.

- **Outcome 1:** all six shapes in the intent are quoted and each has a test case. The unchanged shapes are pinned too. The loop in `defused()` settles, because each pass only wraps references that weren't already wrapped. I saw no backtracking cost on long adversarial input (up to about 39,000 characters, each under 10 ms).
- **Outcome 2:** `_issue_base()` now asks the tracker, so the board and `_remote_of()` share one rule for reading a remote. The fake-`ssh` test covers aliases, plain `github.com` and other hosts.
- **Outcome 3:** the only new subprocess the board causes is `ssh -G`, run once per URL, and it makes no network call.
- **Contract:** the tracker is loaded only where `archive.target` names it (through `ids_mode()`), and the board still writes nothing.

## Notes

- NIT: scripts/trackers/github.py:64: a task-list box between the marker and the reference (`Fixes:\n- [ ] #12`) is still sent unquoted (I ran it). The class takes `[` but not `]`, and the pattern is meant to err towards a match. Allow `\[[ xX]\]` after a list marker and add a case. `notes.md` already records this, and I haven't checked whether GitHub closes on this shape {robustness S med}
- NIT: scripts/trackers/github.py:66: `LINK_TEXT` misses link text with an unbalanced `]` inside a code span (``fixes [`a]`](<issue URL>)`` goes unquoted). This is a very unlikely shape {robustness S low}

**Done well:** `_remote_of()` and `issues_url()` share `_named_repo` and `_alias_repo`, so the duplicate pattern in the board is gone rather than copied. The test also reads the fake `ssh` log, which proves the answer is cached. The change in behaviour for `notgithub.com` is recorded in `notes.md`.

**What I ran:**
- `git status; git diff`
- A throwaway script in `$TMPDIR` that loads `github.py`, then calls `defused()` on edge shapes and long inputs.
- `uv run --group dev pytest -q -n 1 tests/test_pull_request.py tests/test_board.py -k "marker_an_entity or survives_defusing or no_pair or issue_link or remote_of or alias"`: 149 passed.

The first few shell calls exited 75 because the machine's slots stayed short. Later retries ran, so nothing the verdict rests on is missing. The gate record (`build/round-1.gate.md`, attempt 2, `Scope: round`) is PASS. Attempt 1's one failure, the unregistered `_ISSUES` cache, is fixed in `tests/in_process.py`.
