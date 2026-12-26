VERDICT: PASS

No Critical or High finding is in the code this change touched. The gate record (`build/round-1.gate.md`) is green, and I didn't run the gate.

- PREEXISTING: scripts/closing.py:4086: a proposed release's `add -f -- *report["files"]` reads each name as a pathspec, not a literal path. The local release's `git add` (scripts/sdlc.py:11019) and `_put_back()`'s `reset` and `checkout` (scripts/sdlc.py:10543–10545) do the same. A tracked file named `*` or `[ab]` that `after_bump` or `prepare` changes therefore matches other files too. I tried it in a scratch repo: with a tracked file named `*`, `read-tree HEAD` and then `add -f -- '*'` in a separate index also staged an ignored `secret.env`. The `swept` check compares only against `report["files"]`, so it wouldn't catch that file, and the release commit would push it to the remote. Fix: run these calls with `--literal-pathspecs` (or `GIT_LITERAL_PATHSPECS=1` in their env), as closing.py:5042 already does.
- FINDING: The intent's outcome says every path list a release hands back to git "round-trips byte for byte". That holds for a name that isn't UTF-8, but not for one that contains pathspec glob characters. Git reads those as patterns, and in a pull-request release that can put ignored files in the pushed commit (see the PREEXISTING item above). Adding `--literal-pathspecs` would fit this change's scope, or it can go in its own change.

## Notes

**Trust boundaries.** The untrusted input here is file names in the host repo, read from git and passed back to git as arguments, plus the release's JSON output.
- *Tampering / injection:* every name passed back to git follows `--`, so a name starting with `-` can't act as an option. Pathspec glob characters are the exception, covered above.
- *Information disclosure:* `_others()` now reads with `surrogateescape` instead of `replace`. That makes the R4 stray check stronger. Before, an untracked file whose name isn't UTF-8 was read with a replacement character, so it never matched the name `git add -A` staged, and could be proposed instead of refused. `test_a_stray_named_with_bytes_that_aren_t_utf_8_is_never_taken` pins the fix.
- *Output:* `_json_text()` runs `backslashreplace` after `json.dumps(ensure_ascii=False)`. Only lone surrogates can't be encoded as UTF-8, and they only appear inside JSON strings, so the output is still valid JSON. A raw C1 byte such as 0x9b (CSI) is written as `\udc9b` instead of reaching the terminal raw, which helps against terminal-escape injection.
- *Denial of service:* the release no longer raises `UnicodeDecodeError` partway through, after its files are already edited. `_put_back()` now runs its git calls through `_git_err()` (`errors="replace"`), so git's error text can't raise either.

**Medium, unchanged code:** scripts/closing.py:3989 (`_release_unready()`) still reads `ls-tree -z` through `sdlc._git()`, which decodes strictly. If `report["files"]` already holds a name that isn't UTF-8 at that point, it would raise. As far as I can tell the file list there holds only the release's own planned files, so this is a correctness point, not an exploit. Fix: read it with `sdlc._git_paths()`.

**Low:** `_restore_release()` with `built=True` unlinks every file in `report["files"]` that isn't in the set `ls-tree` returns. If `_git_paths()` returns None, that set is empty and every file would be unlinked. The old code did the same (`{""}`), so nothing changed here. Those files are the release's own edits, and `_release_unready()` refuses any that HEAD lacks and that exist on disk.

**Dependencies, secrets, agent features:** this change adds no dependency, no secret and no model-facing surface.

**What I checked and ran:**
- Read the intent, decisions (D1, the JSON escape: I agree, because the report's lists feed later steps), the diff, the gate record, and the call sites of `_git`, `_git_bytes` and `_git_said` in `closing.py`'s proposed-release path.
- Ran one scratch-repo test in a temp dir, since removed, to confirm the pathspec glob behaviour.
