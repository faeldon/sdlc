The board's next step for a change `train --begin` left out no longer names a close or ship by hand. It now shows the same words as its need under Needs you. Every other stopped landing keeps its old wording. The tests and lint I ran pass; I didn't run the full suite, so the gate's run will be the first.

I left the work uncommitted. It touches `scripts/board.py`, `tests/test_board.py` and `docs/REFERENCE.md`. This is Tier 1 and touches one code file, so there is no `plan.md`. I wrote no `checks.md` and left nothing in `notes.md`.

## What changed

In `next_action()`'s stopped-landing branch, when the stop was recorded after begin (`run_records.BEGIN_AFTER`), the next step is now:
- **With a problem recorded:** `the landing stopped at begin: <first problem>`. That is the need's own wording, so the card and the need agree. Only when the problem doesn't already name `/sdlc-factory:land NNN` is `, then /sdlc-factory:land NNN` added. Begin's problem always ends with that command, so without the check it would appear twice.
- **With no problem recorded:** `the landing stopped at begin: the train left it out: bring it up to date with /sdlc:ship NNN from its worktree, or sdlc.py resolve, then /sdlc-factory:land NNN`.
- **Any other stop:** unchanged, `… fix what it names, then /sdlc-factory:land NNN, or /sdlc:close|ship NNN by hand`.

## The test

`test_a_change_left_out_at_begin_names_its_own_way_on` runs at both `test` and `shipped` and checks:
- Begin's real problem gives the exact need wording, with no `by hand`.
- With no problem, the fallback wording is used.
- A problem that doesn't name the landing gets `, then /sdlc-factory:land 030` added.
- A stop at `gate` still ends ` by hand`.

## Proving the test can fail

Tier 1 counts the Approach as its requirements:
- **Begin's own next step, and no `by hand`:** I changed the condition to `== "never"`. The new test failed on its assertion, showing the old `fix what it names … /sdlc:close 030 by hand` text. I put the code back and it passed again.
- **No doubled landing command:** I changed the guard `land in said` to `land in "x"`. The test failed on its assertion, showing `… then /sdlc-factory:land 030, then /sdlc-factory:land 030`. I put it back and it passed again.

## Tests run
- The new test, both cases: 2 failed before the code, 2 passed after.
- The four landing-stop tests by name: 6 passed.
- A `-k` selection of 29 board tests: all passed.
- `ruff check` and `ruff format --check` on the two changed Python files: clean.

## The lists your docs restate

`git grep -n "fix what it names"` over the README, `docs/`, the scripts and the skills found the wording restated only in `docs/REFERENCE.md` (the board's Landing paragraph). I added a clause there for the begin stop.

## Decisions

- DECISION: [default: spec] Start the begin stop's next step with `the landing stopped at begin:`, not the Approach's `the train left it out at begin:`. Going ahead with this unless told otherwise.
  - OPTION: `the landing stopped at begin: <problem>` — the same words as its need under Needs you; begin's problem already starts `left out of the train:`, so the train still gets named
  - OPTION: `the train left it out at begin: <problem>` — the Approach's literal words; reads `the train left it out at begin: left out of the train: …`, saying it twice
  - WHY: the intent's open question recommends that the card and the need agree, and the Approach's prefix repeats the problem's own opening words

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_board.py::test_a_change_left_out_at_begin_names_its_own_way_on tests/test_board.py::test_a_stopped_landing_is_in_needs_you tests/test_board.py::test_a_landing_card_names_the_landing_not_close tests/test_board.py::test_a_change_left_out_at_begin_needs_you
$ uv run --group dev ruff check scripts/board.py tests/test_board.py
$ uv run --group dev ruff format --check scripts/board.py tests/test_board.py
$ git grep -n "fix what it names" -- README.md docs plugins/factory/README.md scripts skills plugins/factory/skills
```
