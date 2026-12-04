I built both fixes, and the full gate passes (4247 tests). Everything is uncommitted; HEAD is still `a9d3dbd`.

- **`resolve --continue` (bug 2026-12-04-9):** it now stages any tracked file you edited beside the conflicted ones, so the rebase goes on. Those files are listed in a new `outside` field, in `resolved`, and in `conflicts.md`. When git still won't go on, the refusal lists every path in the worktree next to git's message.
- **Close (bug 2026-12-04-11):** the `Close` commit now holds only close's own register edits, made on the copy the base branch has committed. Another session's uncommitted entry stays in the main checkout, with close's edits beside it, and its own `inbox-commit` then records it as a separate `File` commit.

One existing test had to change: `test_close_and_inbox_commit_keep_both_entries` (from change 134) asserted the old behaviour, where the late entry landed in the `Close` commit and `inbox-commit` then found nothing to record. That is the bug this change fixes. I rewrote its ending to expect the new outcome; the intent lists 134 under `reworks:`.

## Plan
I wrote `plan.md` before any code. Since then it gained one note: close stages its register text even when its edits leave it unchanged, so nothing another session staged in the gap can ride along in the `Close` commit.

## Slices built
1. **R1–R3** (`scripts/sdlc.py`): two new helpers. `_unstaged()` reads, before any `git add`, which tracked files differ from what is staged, leaving out the conflicted files and `.sdlc/last-id`. `_blocking()` lists every path `git status` shows. `continue` stages the edited files with `git add -A` and adds them to the list of resolved files; the existing `finish()` already writes `resolved` and `conflicts.md` from that list.
2. **R4:** both "won't go on" refusals now name the paths `_blocking()` finds, then git's message.
3. **R5** (`skills/ship/conflict.md`): Step 0 gains a paragraph on `outside`, Step 3 reads those files too, and the abort rule is unchanged.
4. **R6–R10** (`scripts/closing.py`, `_close_commit()`):
   - The text committed is close's plan run on the register as HEAD has it, staged directly without `git add` of the file.
   - The working copy gets close's edits next to the other session's, unless the plan refuses on that copy or the copy changed while close read it. Then it is left exactly as it was, and the report says why in a new `register_left` field.
   - If the commit fails, the folder and staged files are put back, and the working register is restored only if close wrote it.
5. **Docs:** both functions' docstrings, and `docs/REFERENCE.md` (the resolve paragraph and the register paragraph).

## Tests added
- R1, R2: `test_resolve_continue_stages_edits_outside_the_conflicted_files`. It was refused before the fix, as in the bug.
- R3: `test_resolve_outside_never_names_a_cleanly_merged_file`
- R4: `test_resolve_refusal_names_what_blocks_the_rebase`
- R5: `test_ship_conflict_says_edits_outside_the_list_are_named`
- R6, R7: `test_close_commits_only_its_own_register_edits`, marked `portable` so the Windows CI job runs it, plus the rewritten 134 test.
- R8: `test_close_leaves_a_register_it_cannot_merge_into_and_says_why`, run once for each of its two cases.
- R9: `test_a_failed_close_commit_keeps_another_sessions_register_edit`. It **passed before the fix**, because the old failure path already restored the copy it had read. To show it can fail, I made the new code restore HEAD's copy instead: the test failed, and passed again once restored.
- R10: the two existing tests pass unchanged. The spec places `test_close_files_and_retires_in_the_close_commit` in `tests/test_push.py`, but it is in `tests/test_register_lands.py`.

Each new test except R9's failed before its code, for the expected reason. That run is not in the Evidence below. Nothing in `notes.md`, no `checks.md`, and no decisions raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_sdlc.py -k "outside or blocks_the_rebase"   (before the code)
3 failed, 2 passed, 295 deselected in 1.76s
exit: 0   (this is `tail`'s exit; pytest's own was not captured)

$ uv run --group dev pytest -q tests/test_sdlc.py -k "resolve"
10 passed, 290 deselected in 5.28s
exit: 0

$ uv run --group dev pytest -q tests/test_skills.py
502 passed in 0.91s
exit: 0

$ uv run --group dev pytest -q tests/test_register_lands.py tests/test_push.py
34 passed in 25.92s
exit: 0

$ uv run --group dev pytest -q tests/test_register_lands.py -k failed_close_commit   (with the restore deliberately broken)
1 failed, 14 deselected in 1.39s
exit: 0   (this is `tail`'s exit; the run shows 1 failed)

$ uv run --group dev pytest -q tests/test_register_lands.py -k failed_close_commit   (put back)
1 passed, 14 deselected in 1.16s
exit: 0

$ uv run --group dev ruff check .
All checks passed!
exit: 0

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 243 > /tmp/check-243.log 2>&1; echo "exit: $?"
exit: 0

$ grep -E "passed|failed|error" /tmp/check-243.log | grep -v "^warning" | head -5
All checks passed!
4247 passed, 29 skipped in 283.58s (0:04:43)
✔ Validation passed
✔ Validation passed
exit: 0

$ git status --short; git log --oneline -1
 M docs/REFERENCE.md
 M scripts/closing.py
 M scripts/sdlc.py
 M skills/ship/conflict.md
 M tests/test_register_lands.py
 M tests/test_sdlc.py
 M tests/test_skills.py
?? .sdlc/work/243-stage-only-own-edits/
a9d3dbd File 2026-12-04-11
exit: 0
