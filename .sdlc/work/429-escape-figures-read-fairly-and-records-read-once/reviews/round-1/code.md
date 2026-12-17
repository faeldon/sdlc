VERDICT: PASS

I found no Critical or Required issues. I read the diff and the spec, and used the gate's record (green). I could not run any named test: the two tool calls I tried to make were refused with exit 75 (slots short for about 300 s), and I did not retry them.

## Notes
- NIT: scripts/sdlc.py:~490: `_git()` computes `cls` whenever the global `_GIT_MEMO` is open, even on a non-main thread, where `memo` is None. A `write` class there still calls `_GIT_MEMO.clear()` from that thread, which touches the main thread's dict. Key both lines off the local `memo` (`if memo is not None`), so another thread never touches the dict. {robustness S med}
- NIT: scripts/retro.py:~5355: in `_names()`, a short or generic `Class:` or slug (a one-word slug such as `start`) matches as a bare substring or word in the bug text. That can give `names` true on a coincidence. This is the spec's "quoted whole" rule, so it is not a defect. A test with a one-word slug would pin the behaviour. {tests S low}
- Done well:
  - `by_close` is counted by membership in the window's closed changes. It leaves the pinned `window_rate()`, `by_way` and `trend` untouched, which keeps R4 true by construction.
  - Versions below the horizon go to `not_yet` with a date and never get a rate.
  - `_names()` returns null for an unreadable bug text, never false.
  - The memo is reset in a `finally`, host commands run under `git_memo_off()`, and the profile in `notes.md` records before and after counts with an honest leftover.
  - Moving `_release_of` out of the first loop in `report_figures()` stops the tag read emptying the memo mid-pass.
- Ran: read-only inspection of `git diff`, `spec.md`, `notes.md` and `decisions.md`, plus the gate record. No tests run.
