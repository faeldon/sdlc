# 814-one-reading-of-who-made-each-edit — entries

## [2027-01-01-16] [nit] correct the count in `_factory_beside()`'s docstring

Left undone by 814-one-reading-of-who-made-each-edit, filed as a nit when it landed: `tests/test_modules.py`'s `_factory_beside()` docstring says "all eight others"; there are eleven now, twelve with `round_edits.py`. It was already wrong before this change.
See .sdlc/work/814-one-reading-of-who-made-each-edit/notes.md in its commit.

Theme: docs
Paths: tests/test_modules.py
Cost: S
Value: low
Raised by: 814-one-reading-of-who-made-each-edit

## [2027-01-01-17] [idea] land-check names an unread patch round's tree at stage test

Left undone by 814-one-reading-of-who-made-each-edit, carried forward when it landed: At `stage: test`, `land-check` names no signal when a patch round's tree won't read: its batch can be clear though `land` then refuses with the unread words. That was true before 814 too; the landing's refusal holds, so nothing lands unnamed, but the train begins and then ejects. A `stage: test` `unread` signal in `land_signals()` would say so before the yes.
See .sdlc/work/814-one-reading-of-who-made-each-edit/notes.md in its commit.
Raised 2027-01-01.

## [2027-01-01-18] [idea] make the first landing and a put-back treat an edited-after-round file the same way

Left undone by 814-one-reading-of-who-made-each-edit, carried forward when it landed: code: plugins/factory/scripts/landing.py:230: At `stage: test`, the two landings now disagree on the same path, against R4. `_ship_args()` counts `owners['after']` as made, so `sdlc.py ship` adds an untracked file a round made and that was edited after the round ended. On a put-back, `unmade_edits()` counts only `owned`, so the same path is refused. Fix: treat `after` the same way on both landings (refuse it at `stage: test` too), or confirm the spec means this difference. Failure scenario: Round 1 creates untracked `gen.txt` and ends with a DONE-TREE, then a person edits `gen.txt`. The first landing runs `ship --add=gen.txt` and commits the unreviewed edit. On a put-back the same state is refused as changed after patch round 1 ended. (true, but against the spec or a recorded answer: R8 tells `_ship_args()` to add what the reading puts in `owned` or `after`. The old code did the same, through the round's snapshot. `land_unreviewed()` names the edit before the yes, because its hash differs from the reviewed round's, so nothing lands unnamed.)
See .sdlc/work/814-one-reading-of-who-made-each-edit/notes.md in its commit.
Raised 2027-01-01.

## [2027-01-01-19] [idea] word a put-back refusal of a round-edited, previously untracked file as put back, not remove

Left undone by 814-one-reading-of-who-made-each-edit, carried forward when it landed: code: plugins/factory/scripts/round_edits.py:148: On a put-back, the landing can tell the person to delete a file the patch round edited and that was reviewed. `mine = (paths | took) - there` drops any path the ask listed as UNTRACKED, even when the round changed it. `unmade_edits()` then names it, and `unmade_said()` words it as 'remove', because it is in neither `owned` nor `after`. 789 R4 avoids exactly this for `after` paths. Fix: leave the refusal as R6 asks, but word a path the round's own diff names like the `after` case, put back rather than removed, or check the wording with the spec. Failure scenario: `notes.txt` is untracked before round 1 opens, and round 1 edits it and ends done. On a put-back, `_amend_patch()` refuses with UNMADE_SAID words telling the person to remove `notes.txt`, and doing so throws away round 1's edit. (true, but against the spec or a recorded answer: R6 asks for exactly this. Its put-back case is refused "in `UNMADE_SAID`'s words", and the spec's case C says "Its content before `k` is no round's".)
See .sdlc/work/814-one-reading-of-who-made-each-edit/notes.md in its commit.
Raised 2027-01-01.
