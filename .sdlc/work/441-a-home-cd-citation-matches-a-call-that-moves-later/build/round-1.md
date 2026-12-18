I've built change 441 (Tier 1). A citation like `cd <own checkout> && <rest>` now counts as run when `<rest>` matches a recorded call whole and the session was at home before that call, even if the call itself `cd`s somewhere else later. That is the shape that stopped 436's behaviour check three times. Everything else is judged as before. The work is uncommitted, and the gate hasn't run on it yet.

I wrote no `plan.md`, because the Approach touches only three files and the intent says Tier 1 needs none at that size. I left nothing in `notes.md`.

**One slice, in `plugins/factory/scripts/evidence.py`**
- `_home_walk(calls, own)` is the existing `_home_calls()` loop, now returning two lists: the calls that started at home, and of those the ones whose every move is home. Where the session is after each call is unchanged.
- `_home_calls()` is now a thin wrapper that returns the second list. Its docstring names `_home_walk()`, and the walk's rules (including the 305/322/337 references) moved into `_home_walk()`'s docstring, which notes this change (441).
- `_home_run(calls, rest, own, name)` looks for `rest` in the calls that ran at home, plus any call that started at home and matches `rest` whole. So a part of a call is still found only among calls whose every move was home, and the usual rule (latest run wins) still applies.
- Both places that judged the text after a `cd` home now go through `_home_run()`: `evidence_problems()`'s `lookup()` and `_ran_in()` (which the copied-reply check uses).
- I added one sentence on the new rule to the module docstring's "A `cd` home" paragraph. The factory README doesn't state the old rule; it points to that docstring, so it needed no edit.
- `tests/test_modules.py`: I added `_home_walk` and `_home_run` to the list of names `evidence.py` holds (`EVIDENCE_NAMES`).

**Tests added to `tests/test_evidence_record.py`**
- `test_a_cd_home_matches_a_whole_call_that_moves_later`: 436's shape (`S=$PWD/…; D=$(mktemp -d); cd $D && …`), cited with a leading `cd` home, is satisfied for the builder and for the behaviour check, in the main checkout and in a worktree. With a `!` in front, a red run passes and a green run is still reported as exiting 0. I ran it before the fix and it failed as expected: "the session never ran it".
- `test_a_cd_home_still_refuses_a_part_after_a_move_or_a_call_made_away`: three cases still read as never run:
  - only the tail of the moving call cited after a `cd` home, for both roles;
  - the whole call, when it was made after the session had moved away with no reset line;
  - a later call made after the moving one.

  This test passed before the fix too, which is what it should do: it pins the behaviour that mustn't change.

The final run was 241 passed across `tests/test_evidence_record.py` and `tests/test_modules.py`, with the existing 305, 322 and 337 tests unchanged. Ruff check and format are clean on the three files.

None — no `DECISION:` lines.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py
```

I fixed the round-1 gate failure; the gate itself hasn't run again yet. The one failing test was `test_rework_hands_the_builder_its_cheap_nits` in `tests/test_factory_loop.py`, and its failure had nothing to do with the evidence change. The other 6,654 tests passed.

**Cause:** that test checks that a size-M nit ("later") never reaches the builder's prompt by asserting `"later" not in prompt`. The prompt includes the path to `factory.py`, which goes through this worktree, and this change's folder name ends in `-moves-later`. So the word matched the path, not a nit.

**Fix:** the assertion now looks for the nit's own text, `"src/b.py:2: later" not in prompt`. The test proves the same thing (the M nit isn't passed on) and no longer depends on the worktree's name. I changed nothing in `evidence.py` this round. That test now passes on its own (1 passed), and ruff check and format are clean on the file.

Other tests that check a short word is missing from a prompt could break the same way under a different folder name. I didn't change them; I left that as an open item in `notes.md` to look into separately.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_loop.py::test_rework_hands_the_builder_its_cheap_nits
$ uv run --group dev ruff check tests/test_factory_loop.py && uv run --group dev ruff format --check tests/test_factory_loop.py
```
