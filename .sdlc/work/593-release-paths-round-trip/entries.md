# 593-release-paths-round-trip — entries

## [2026-12-26-43] [idea] Decode `_git()`'s stderr leniently so a non-UTF-8 path in a git error can't raise

Left undone by 593-release-paths-round-trip, carried forward when it landed: `_git()` decodes git's stderr strictly too, though it discards it: any `_git()` call whose git error names a path with bytes that aren't UTF-8 raises. 593 moved only the release's calls that hand such names back (`_put_back()`'s reset and checkout) to `_git_err()`.
See .sdlc/work/593-release-paths-round-trip/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-44] [idea] Make `closing._handoff()` print a child's JSON through `_json_text()` so a surrogate can't raise

Left undone by 593-release-paths-round-trip, carried forward when it landed: `closing._handoff()` reparses a child's JSON and prints it with `json.dumps(…, ensure_ascii=False)`: a surrogate in it would raise there. Close reads no such names today.
See .sdlc/work/593-release-paths-round-trip/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-45] [idea] Run the release's add, reset and checkout with `--literal-pathspecs` so a glob-named file can't pull in ignored files

Left undone by 593-release-paths-round-trip, carried forward when it landed: pre-existing: scripts/closing.py:4086: a proposed release's `add -f -- *report["files"]` reads each name as a pathspec, not a literal path. The local release's `git add` (scripts/sdlc.py:11019) and `_put_back()`'s `reset` and `checkout` (scripts/sdlc.py:10543–10545) do the same. A tracked file named `*` or `[ab]` that `after_bump` or `prepare` changes therefore matches other files too. I tried it in a scratch repo: with a tracked file named `*`, `read-tree HEAD` and then `add -f -- '*'` in a separate index also staged an ignored `secret.env`. The `swept` check compares only against `report["files"]`, so it wouldn't catch that file, and the release commit would push it to the remote. Fix: run these calls with `--literal-pathspecs` (or `GIT_LITERAL_PATHSPECS=1` in their env), as closing.py:5042 already does.
See .sdlc/work/593-release-paths-round-trip/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-46] [nit] `_release_unready()` still reads `ls-tree … -z` through the strict `sdlc._git()`, then splits on `\0` by hand.

Raised by the code review of 593-release-paths-round-trip, round 1: scripts/closing.py:3989: `_release_unready()` still reads `ls-tree … -z` through the strict `sdlc._git()`, then splits on `\0` by hand. This is the one release-path read that 593 left on the strict decode. It only sees `report["files"]`, which looks empty before a release's commands run, so I couldn't show it raising. Switch it to `sdlc._git_paths()` so no path read in the release code can raise

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 593-release-paths-round-trip (correctness)
