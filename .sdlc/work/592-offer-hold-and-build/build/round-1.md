Overlapping changes now get both answers in the build question: the hold and `yes`, with the script saying which to recommend. The full gate passed (remote gate run 51894727202, plugin validation passed), and the work is left uncommitted.

This is a Tier 1 change touching four files, so I wrote `plan.md` first: one slice, with the files, the tests and rollback (nothing outside the repo; `git revert` undoes it).

## What changed

- **`holding.py`, `held_question()`:** with overlaps only (no `depends_on:` wait, so `first` stays false), both answers go in the dialog:
  - `[hold.answer, "yes", …]` when any overlap is in the same code (`same_code()`), with `hold.recommended` set to `"hold"`;
  - `["yes", hold.answer, …]` when they only share files, with `hold.recommended` set to `"yes"`.
  - `hold.typed` is now what overflows, then `hold.plain`; `hold.answer` is no longer on it.
  - The question now says "the landing train absorbs that, or `<answer>` holds it instead", then one sentence from the new `_recommended()`: "Recommended: hold, since it reaches the same code as 288-open-one's named_fn." or "Recommended: yes, since it only shares files with 288-open-one."
  - A `depends_on:` wait and a seed's `hold_only` question are unchanged.
- **`holding.py`, `held_lines()`:** with overlaps only, the short form gets one more `⚠ ` line saying what the hold does, plus the recommendation. The person reads the short form, so the reason has to be there too.
- **Build skill:**
  - `SKILL.md` Step 2: with overlaps only, both answers are offered in the printed order, and the one `hold.recommended` names is labelled ` (Recommended)`, which is not part of the answer.
  - "What the change waits on" now says an overlap holds nothing unless the hold is chosen.
  - `hold.md` Step 0 now says what `hold.first` and `hold.recommended` mean.
  - I reworded the hold paragraph more tightly to keep `SKILL.md` under its 31,500-byte budget: it is now 31,481.
- **README:** the overlap paragraph no longer says the hold is taken only when typed.

## Tests (`tests/test_holding.py`)

- `test_a_same_code_overlap_offers_the_hold_first_and_recommends_it` (renamed): the dialog is `[yes, build once 288 land / yes / show the details / change the reviewers or rounds]`, typed is `[no, plain]`, `recommended` is `hold`, and the "Recommended: hold" reason appears in both the long and short forms. Tier 1 and Tier 2 seeds are covered the same way.
- `test_a_small_overlap_offers_yes_first_and_the_hold_second` (renamed): the whole `hold` dict with `recommended: "yes"`, the dialog `[yes / yes, build once 288 land / show the details / change the reviewers or rounds]`, and the reason in both forms. A Tier 1 seed gets `[yes, hold, edit the intent, change the tier]`.
- `test_a_held_question_approves_the_run`: its overlap case now expects `yes` first, the hold second and `recommended` `yes`. Its `depends_on:` cases are unchanged and still pass.

## Proving the tests can fail

- **Hold first when an overlap is in the same code:** I flipped `any(same_code(...))` to `not any(...)` in `held_question()`. Both overlap tests failed on their `hold` assertions. I restored it and they passed.
- **The recommendation in the short form:** I disabled the new line in `held_lines()` with `and False`. Both overlap tests failed on the "the short form" assertion. I restored it and they passed.
- **The old answer order now fails:** before the code change, all three tests failed on the dialog's answers and `typed`.

## Docs checked

I ran `git grep` for "typing the hold", "hold is taken only", "is no option", "holds it instead", `hold.first` and `hold.typed` across the `.md` and `.py` files. Only the README, `SKILL.md` and `hold.md` restated the old order, and all three are updated. `docs/` has no wording about the hold's answers.

`plan.md`: during the build I added the `hold.md` edit and the `SKILL.md` byte-budget trim. `notes.md`: nothing.

- DECISION: [default: spec] Let the short form's existing rule (`dialog_answers()`: the `yes…` answers, then `show the details`, then the rest, cut to four) pick which answer goes to typed. Going ahead unless told otherwise.
  - OPTION: existing rule — a Tier 2 seed's `revise a requirement` and a Tier 1 seed's `change the tier` go to typed, as the intent recommended; for a change it's `no`, the same as with a `depends_on:` hold today
  - OPTION: special-case a change to type `change the reviewers or rounds`, as the intent's open question suggested — matches the intent, but needs a second ordering rule just for overlaps
  - WHY: one rule for every held question; `no` is already the answer a dismissed dialog gives
- DECISION: [default: scope] Add a `⚠ ` line to the short form saying what the hold does and why the recommendation. Going ahead unless told otherwise.
  - OPTION: add the line — the person sees the reason in the form they actually read
  - OPTION: reason only in `details` — smaller diff, but the `(Recommended)` label has no reason beside it unless the person opens the details
  - WHY: the intent says the recommendation is the script's; this line is where the person sees it

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_holding.py tests/test_short_questions.py tests/test_skills.py
$ uv run --group dev ruff check plugins/factory/scripts/holding.py tests/test_holding.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 592
```
