VERDICT: PASS

## Notes
- NIT: AGENTS.md:434: the Windows invariant says every text-mode `subprocess.run` names `encoding="utf-8"`. It stays true, because `_gh()` is now bytes-mode and names none. A clause saying a body sent to `gh` goes as bytes would help the next person who sees `_gh()` and reads it as a violation. The docstring on `_gh()` already says this. {docs S low}

Done well:
- The diff changes one private call. It adds no command, key, path or default, so no doc claim became false.
- The reason for the change is in `_gh()`'s docstring, which is where a reader would look. It is not repeated in the context docs.

Read:
- `intent.md`
- The diff of `scripts/trackers/github.py` and `tests/test_windows.py`
- AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, by grep for mentions of text-mode, encoding or `\r`

I ran no commands beyond `git status`, `git diff` and grep.
