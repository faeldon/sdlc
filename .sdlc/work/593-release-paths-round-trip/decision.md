DECISION: READY

**Why:** Every requirement has a test that fails on the old code (the test reviewer's account). The code and security reviews are both `VERDICT: PASS`, with no Critical or High finding open. The builder's one departure, leaving `_release_unready()`'s `ls-tree` read on `_git()`, is explained in `plan.md` and accepted by the test reviewer. The pathspec-glob fault is pre-existing and sits in `notes.md`, not in this diff.

**Open items:**
- Code reviewer, nit: `scripts/closing.py:3989` `_release_unready()` still reads `ls-tree -z` through the strict `sdlc._git()`. The security reviewer rates it Medium on unchanged code. I judge it a robustness point: it only sees the release's own planned files, so no reviewer could make it raise.
- Code reviewer, nit: `_git_paths()` and `_json_text()` have no direct unit test. The release tests cover them end to end.
- Test reviewer, nit: `tests/test_release.py:1228` has test modules importing each other's helpers.

**Decisions to confirm:**
- SETTLED: D1: the spec and the builder's REASON settle it. The report's `files` and `untracked` lists are read back into git, so the `\udcXX` JSON escape has to round-trip. Neither the commit message nor the changelog shows a name. The behaviour, security and code rounds each agreed with it.

**What the person should see at the landing:**
- SHOWN: D3, a security finding: "round-trips byte for byte" holds for non-UTF-8 names but not for names containing glob characters. Git reads those as patterns, and in a pull-request release that can stage an ignored file. This is pre-existing and not made worse here. It is carried below as a seed.
- SHOWN: the disk variants of the new tests skip on macOS, because the filesystem refuses the name. The index-only variants run there.

**For the person at ship:**
- Look first at `scripts/sdlc.py` `_git_paths()`, `_json_text()` and `_put_back()`.
- Look second at `scripts/closing.py` `_emit`, the only edit to that sensitive file.
- This change touches no published interface the person hasn't approved.

- IMPACT: patch — a release no longer raises on a tracked file whose name isn't UTF-8. Nothing anyone receives changes otherwise.

- UNDONE: `_git()` decodes git's stderr strictly too, though it discards it: any `_git()` call whose git error names a path with bytes that aren't UTF-8 raises. 593 moved only the release's calls that hand such names back (`_put_back()`'s reset and checkout) to `_git_err()`. → seed: Decode `_git()`'s stderr leniently so a non-UTF-8 path in a git error can't raise
- UNDONE: `closing._handoff()` reparses a child's JSON and prints it with `json.dumps(…, ensure_ascii=False)`: a surrogate in it would raise there. Close reads no such names today. → seed: Make `closing._handoff()` print a child's JSON through `_json_text()` so a surrogate can't raise
- UNDONE: pre-existing: scripts/closing.py:4086: a proposed release's `add -f -- *report["files"]` reads each name as a pathspec, not a literal path. The local release's `git add` (scripts/sdlc.py:11019) and `_put_back()`'s `reset` and `checkout` (scripts/sdlc.py:10543–10545) do the same. A tracked file named `*` or `[ab]` that `after_bump` or `prepare` changes therefore matches other files too. I tried it in a scratch repo: with a tracked file named `*`, `read-tree HEAD` and then `add -f -- '*'` in a separate index also staged an ignored `secret.env`. The `swept` check compares only against `report["files"]`, so it wouldn't catch that file, and the release commit would push it to the remote. Fix: run these calls with `--literal-pathspecs` (or `GIT_LITERAL_PATHSPECS=1` in their env), as closing.py:5042 already does. → seed: Run the release's add, reset and checkout with `--literal-pathspecs` so a glob-named file can't pull in ignored files
