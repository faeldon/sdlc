# Plan

> Tier 1 with four files to touch, so a plan: what changes where, in what order, and which test
> proves each part of the Approach.

## Files to change

- `plugins/factory/scripts/holding.py`: `held_question()`'s `not first` branch builds `shown` as
  the `first` branch does, `[answer, "yes", …rest]` when any overlap is in the same code
  (`same_code()`), `["yes", answer, …rest]` otherwise; `typed` is `[*shown[4:], plain_hold]`, as
  with a wait; `hold["recommended"]` is `"hold"` or `"yes"` (absent with a wait, where nothing
  changes). The clause says the train absorbs the overlap or `answer` holds it, then one
  `Recommended:` sentence with its reason (`_recommended()`). `held_lines()` adds one `⚠ ` line
  for the short form saying what the hold does and the same recommendation.
- `plugins/factory/skills/build/SKILL.md`, Step 2's paragraph on a hold: with overlaps alone both
  are offered in the printed order, the one `hold.recommended` names labelled `(Recommended)`.
  Its *What the change waits on* paragraph says an overlap holds nothing unless chosen, and
  `hold.md`'s Step 0 says what `hold.first` and `hold.recommended` say. The paragraph is
  tightened to keep `SKILL.md` under its byte budget.
- `plugins/factory/README.md`: the paragraph on overlaps no longer says the hold is typed only.
- `tests/test_holding.py`: the two overlap tests and the overlap case in
  `test_a_held_question_approves_the_run`.

Reused: `same_code()`, `_overlaps()`, `factory._listed()`, `ask_fields()`/`dialog_answers()`,
which already put every `yes…` answer first in order and keep `show the details` in the dialog,
so the short dialog needs no change.

## Work order

One slice: the script's answers and `recommended`, the short form's line, then the skill and
README wording.

## Tests

- Same-code overlap (`test_a_same_code_overlap_asks_yes_first_and_says_so`, renamed to say the
  hold comes first): dialog `[hold, yes, show the details, …]`, `recommended` `hold`, the hold not
  on `typed`, `plain` is, the clause's `Recommended: hold` reason; a seed the same.
- Files-only overlap (`test_a_small_overlap_…`): dialog `[yes, hold, show the details, …]`,
  `recommended` `yes`; a seed the same.
- A `depends_on:` wait: unchanged (`test_a_held_question_approves_the_run`), no `recommended`.

## Rollback

Nothing outside the repo: `git revert` undoes it. A hold approved from the new dialog is the same
`hold` run as one typed today.
