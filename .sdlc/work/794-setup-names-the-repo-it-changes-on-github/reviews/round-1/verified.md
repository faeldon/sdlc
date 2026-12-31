- KEPT: code: C1: important: scripts/trackers/github.py:788: the diff accidentally removes `AttributeError` from `pull()`'s except tuple, so a malformed `gh pr view` reply now crashes `/sdlc:review-pr` with a traceback instead of returning `{why}`
- DROPPED: code: C2: same C1: scripts/trackers/github.py:788: `pull()` loses `AttributeError` from its except tuple and crashes on a malformed reply — the same fault as C1

## Notes

C1 is real. Before the change, line 783 of `pull()` read `except (ValueError, KeyError, TypeError, AttributeError):`. In the worktree that line is now `except (ValueError, KeyError, TypeError):`, which I confirmed by diffing `scripts/trackers/github.py` against 82fb525 and grepping both versions. The spec doesn't ask for this edit and `pull()` isn't part of the change.

The crash C1 describes can happen in the code as written. Inside that `try`, `(pr.get("author") or {}).get("login")` raises `AttributeError` when `author` is a string. `pr["state"].lower()` raises it when `state` is a number. So does the subscript on `self.PULL_LINK_RE.fullmatch(url)[1]`, which is a `TypeError` but is still caught. All of these used to come back as `{why}`.

A malformed reply from GitHub is rare. I kept the change anyway, as important, because it is an accidental regression the change brought in, and it turns a handled failure into a traceback. The fix is to put the one word back.

What I ran: `git diff` against the base, a grep for `AttributeError` in the current file and in the base version, and a read of `pull()`. I ran no tests and not the gate.
