# Plan

> A Tier 1 change touching more than a couple of files gets a plan: the files, the order and the
> proof, written after reading the code.

## Files to change

- `scripts/sdlc.py`, `cmd_inbox_commit()`'s retire check: the two refusals, "its change retires
  it at ship" → "its change's close retires it", "its change removes it at ship" → "its change's
  close removes it". Nothing else in the function moves.
- `tests/test_bugs.py`: the five pinned refusal strings (lines 383, 446, 447, 473, 475, 497).
- `guide/process.md`, *Seeds*: the sentence about `sdlc.py ship` deleting the entry.
- `templates/inbox.md`'s note: "that change's commit deletes the entry" → its close, in its
  `Close` commit.
- `skills/idea/SKILL.md`: the three "at ship" sentences.
- `plugins/factory/agents/arbiter.md` and the seven `reviewer-*.md`: the gate parenthesis,
  extended in the same words in each. (The intent says eight reviewer prompts; there are seven,
  one per `run_records.REVIEWERS`, which `test_no_reviewer_runs_the_gate_or_waits_in_the_background`
  counts.)
- `docs/REFERENCE.md`, *Issues people file*: "which its change retires at ship" restates the nit
  refusal; found by the docs search, not named in the intent.
- `.sdlc/setup.json`, by `sdlc.py record`, after the guide and template edits.

Reused: nothing new; `held_entries()` and `_close_commit()` are what the new wording describes.

## Work order

1. **Refusals.** Change the pinned strings in `tests/test_bugs.py` (red), then the two f-strings
   (green). Prove by putting one f-string back and seeing its tests fail on the assertion.
2. **Docs wording.** The guide, the template and the idea skill. Proved by a `checks.md` check:
   only a revert could bring "at ship" back.
3. **Prompts.** The eight agent files, one shared clause. Proved by a `checks.md` check that every
   reviewer and the arbiter carry it.
4. **Record.** `sdlc.py record` from this checkout; `sdlc.py drift` reports nothing.

## Tests

- The refusal wording (Outcome's refusals): `tests/test_bugs.py`'s existing refusal tests, their
  pinned strings updated.
- The docs' and the prompts' wording: `checks.md`, two checks.
- Drift: the gate's own drift test.

## Rollback

Nothing outside git: `git revert` restores every text. `templates/inbox.md` is `[review]
irreversible`, but a host's copy of the register is never rewritten from it, so reverting restores
the old note for new registers only.
