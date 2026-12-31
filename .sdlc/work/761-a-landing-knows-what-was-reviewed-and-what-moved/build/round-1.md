All three bugs are fixed and the full gate passes: `factory.py check 761` came back green, with ruff, format, the suites and `plugin validate --strict` all passing. Nothing is committed. There's no `plan.md`, I raised no decisions, and I'm not proposing any reviewer skips because every part of the diff changes behaviour.

# 761 — build round 1

## What changed

1. **Edits no reviewer read stay in the signal (2026-12-31-16).** `land_unreviewed()` no longer treats a reviewed patch round's snapshot of the whole tree as reviewed. It starts from the newest build round's snapshot and walks each done patch round in order (`_review_reach()`). A reviewed round marks a path as reviewed only when the round changed that path and opened on content a review had already read. An unreviewed round adds nothing. So does a round whose ask record, snapshot or opening tree can't be read. `patch_unreviewed()`, used on a change a train put back, applies the same rule, starting from the landing commit's content.
   - On purpose, the last case of `test_a_put_back_changes_unreviewed_patch_is_a_signal` now expects a signal: a reviewed round that opened on what an unreviewed round had just changed.
   - `patch_snapshot()` loses its `reviewed` flag, which nothing calls any more.
2. **A conflict in a split file can be resolved by the agent (2026-12-31-17).** A new `split_sides()` sits beside `deleted_sides()`. It looks at commits on both sides of the stack. A file counts as where moved lines went only if a commit took at least 3 lines out of the conflicted file and added them to it. Only lines with real content count, so blank lines and lone brackets prove nothing. The resolver's prompt gets a new part, `train-resolve.md`'s `## split`, and `resolver.md` gets a matching line. `resolve --continue` lets those files through, stages them, records them as carried, and puts them in the marker so the landing's reviewers read them.
3. **The third failed gate always stops a patch round (2026-12-31-18).** `patch_verdicts()` and `_train_verdicts()` now check the gate record's own count of failed attempts before reading `build/patch-<k>.fixes`. Extra words in that file can no longer buy more gate runs.

## Tests added

- `test_a_reviewed_patch_round_clears_only_what_it_changed_on_reviewed_content`: at `stage: test`, a hand edit survives a reviewed round on another file and a reviewed round that opened on the edit. A round whose opening tree can't be read clears nothing. A round that opened on reviewed content clears what it changed.
- `test_a_put_back_change_keeps_an_edit_a_reviewed_round_opened_on`: the same rule on a change a train put back.
- `test_a_split_files_conflict_carries_the_edit_to_where_its_lines_went`, run twice, once with this change doing the split and once with the change below it: the conflict reaches the resolver, the prompt names `new.txt`, and the resolution lands with `carried == ["new.txt"]`. Edits to a file the splitting commit changed but moved nothing to (`README.md`), or one holding only brackets (`braces.txt`), are still refused.
- `test_a_patch_round_stops_at_its_third_red_gate_whatever_its_fixes_say`, run for a person's round and a train's: with 9 words in `.fixes`, the round stops after exactly 3 gate attempts.
- A new prompt case, `train-resolve-split`, with its recorded copy, a stub for `split_sides` in the prompt fixture, and a `NO_REF_MOVES` entry for `_lines_moved` (a `git show` that only reads).

## Each fix broken on purpose, then restored

- **Clearing on reviewed content:** I dropped the `opened[p] != reviewed.get(p, was[p])` check. The test went red on "it opened on an edit no review read", as did the put-back test on "opened on the edit" and the old put-back test on its last case.
- **Reviewed round on another file:** I made the round's snapshot count as wholly reviewed, which is the old behaviour. The test went red on "another file".
- **Unreadable opening tree:** I let a round whose tree couldn't be read clear its paths anyway. The test went red on "a round whose opening tree won't read clears nothing".
- **Gate limit:** I put the old order back in both functions. Both cases went red: `('gate', None)` and `('check', None)` where `('stop', 'the gate was red 3 times')` was expected.
- **Finding the split:** I made `split_sides()` return nothing. Both cases went red on `[] == [('old.txt', ['new.txt'])]`.
- **The fence:** I took `split` back out of `moved` in `train.py`. Both cases were refused with "edited outside its conflicted files: README.md, new.txt".
- **Brackets as evidence:** I let any line count (`SPLIT_LINE_RE = "."`, minimum 2). `braces.txt` was listed and the test went red.
- **A file that moved nothing:** I set `SPLIT_LINES_MIN = 0`. Every changed file was listed and the test went red.

All edits were put back with Edit, and the tests reran green.

## Docs

I searched `plugins/factory/README.md`, `docs/` and the touched modules' docstrings for "modify/delete", "deleted_sides", "changed since its last review", "REVIEWED: yes", "third red gate" and "PATCH_FIXES". Two README passages were out of date and are now fixed: the resolver's fence, and what a reviewed patch round clears. The `cmd_resolve` docstring now names `split_sides()`.

## notes.md

- The landing's `resolve` task outside a train still knows nothing of split files. Only the train's prompt and fence read `split_sides()`, as only they read `deleted_sides()` today.
- On a change a train put back, `patch_unreviewed()` still sees only the paths its patch rounds changed. A hand edit to some other path after the landing commit raises no signal there, as before this change.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q -p no:randomly tests/test_land_base.py -k "clears_only_what or keeps_an_edit_a_reviewed or put_back_changes_unreviewed"`: 3 failed before the fix, for the reasons expected. After it, the wider `-k` run including the older review-signal tests gave 8 passed.
- `uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k third_red_gate_whatever`: 2 failed before the fix. `tests/test_patch_round.py` after it: 58 passed.
- `uv run --group dev pytest -q -p no:randomly tests/test_train_resolve.py -k split_files_conflict`: failed on the missing `split_sides`, then 2 passed.
- `uv run --group dev pytest -q -n 8` over `test_train_resolve`, `test_land_base`, `test_patch_round`, `test_prompts`, `test_land`, `test_train_patch`, `test_resolve`, `test_modules` and `test_git_reads`: 690 passed and 6 failed (the prompt copies, the module line, the memo rule). After fixing those, `test_prompts`, `test_modules`, `test_windows` and `test_git_reads` gave 846 passed and 1 failed; that one, the memo rule, went green with its entry (491 passed).
- `SDLC_RECORD_PROMPTS=1 … -k "recorded_copy and train-resolve"` wrote only the new `train-resolve-split.txt`. The two existing copies were unchanged.
- `uv run --group dev ruff check plugins tests`: all checks passed. `ruff format --check`: 307 files already formatted.
- `factory.py check 761`: the full gate ran green, ending "✔ Validation passed". A second call said the code had already passed and ran nothing.
