# Notes

> What the build of 593 left for later.

## Left for later

- [x] `_git()` decodes git's stderr strictly too, though it discards it: any `_git()` call whose git → seed: 2026-12-26-43
  error names a path with bytes that aren't UTF-8 raises. 593 moved only the release's calls that
  hand such names back (`_put_back()`'s reset and checkout) to `_git_err()`.
- [x] `closing._handoff()` reparses a child's JSON and prints it with `json.dumps(…, → seed: 2026-12-26-44
  ensure_ascii=False)`: a surrogate in it would raise there. Close reads no such names today.

- [x] pre-existing: scripts/closing.py:4086: a proposed release's `add -f -- *report["files"]` reads each name as a pathspec, not a literal path. The local release's `git add` (scripts/sdlc.py:11019) and `_put_back()`'s `reset` and `checkout` (scripts/sdlc.py:10543–10545) do the same. A tracked file named `*` or `[ab]` that `after_bump` or `prepare` changes therefore matches other files too. I tried it in a scratch repo: with a tracked file named `*`, `read-tree HEAD` and then `add -f -- '*'` in a separate index also staged an ignored `secret.env`. The `swept` check compares only against `report["files"]`, so it wouldn't catch that file, and the release commit would push it to the remote. Fix: run these calls with `--literal-pathspecs` (or `GIT_LITERAL_PATHSPECS=1` in their env), as closing.py:5042 already does. → seed: 2026-12-26-45
