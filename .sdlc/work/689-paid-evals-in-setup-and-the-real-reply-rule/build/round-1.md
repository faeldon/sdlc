I built all three parts of 689, test first. The changes are left uncommitted, and the full gate (`factory.py check 689`) passed.

## What changed

1. **Setup shows an eval task.** `CANDIDATE_KEYS` in `scripts/sdlc.py` now has `"cases": ("eval", "evals")`, so `readiness` lists such a task under `candidates.cases`. I also updated the `detect_candidates()` docstring to say setup only points to `cases`, never asks about it. The new test `test_a_task_named_for_evals_is_a_cases_candidate` puts `make evals` in a set-up repo. It checks the task is listed under `cases`, not under `build`, and that `complete` is still true.
2. **Setup's slow gate line.** In `skills/setup/drafts.md` it now says a suite that pays for model calls never goes in the slow gate. It goes in `[cases]`, which asks before each run and shows its cap. When `candidates.cases` lists a task, setup shows it with that note and points to *Your own skills' cases*. It drafts no `[cases]` lines. The new test `test_setup_steers_a_paid_suite_to_cases` checks that line names `[cases]`, `candidates.cases` and the pointer.
3. **Docs.**
   - `docs/FEATURES.md` has a new `skills' cases` entry, after the `slow gate` one.
   - `docs/REFERENCE.md`'s paragraph on `commands.build` has one new sentence pointing to `[cases]`.
   - Two acceptance checks in `checks.md` prove both edits. I tried each by hand and both pass.
4. **The real-reply rule.**
   - `reviewer-test.md`'s bullet is now the Approach's wording.
   - `reviewer-code.md` says the same, shorter.
   - The bullet in `.sdlc/REVIEW.md` now asks for real shapes covered by a test or by a check that replays the records, and says invented replies alone are no fault.
   - As the Approach says, this wording has no test.

## Proof each test can fail

- **Setup shows an eval task:** I changed the `cases` hints to `("evalx",)`. The new readiness test failed on its assertion (`assert set() == {'make evals'}`). I put the line back and it passed.
- **Setup's slow gate line:** I replaced `` `candidates.cases` `` in the line with "a candidate". The new skills test failed on its assertion. I put it back and it passed.
- **The docs:** the two acceptance checks in `checks.md` cover these.
- **The rule:** no test; it is wording only, as the Approach says.

## Tests run

- `pytest tests/test_readiness.py::test_a_task_named_for_evals_is_a_cases_candidate`: red with a `KeyError`, then 1 passed. Its first green run showed the task listed twice; the cause is in the note below.
- `pytest tests/test_skills.py::test_setup_steers_a_paid_suite_to_cases`: red, then 1 passed.
- `pytest tests/test_feature_map.py`: 15 passed.
- `pytest -n 4` over `test_readiness.py`, `test_skills.py`, `test_feature_map.py` and `test_defaults.py`: 923 passed.

## Left in `notes.md`

- One unticked line about an existing bug I didn't fix. On a case-insensitive filesystem (macOS, Windows), `_task_names()` reads one `Makefile` twice, as `Makefile` and as `makefile`, so `readiness` lists each of its tasks twice. My new test compares sets, as the existing candidates test already did.

There is no `plan.md`.

- SKIP REVIEW: behaviour: the only code change is one new entry in `CANDIDATE_KEYS`, which a test reads end to end through `readiness`; the rest is prose in a skill file, two agents, the review doc and the docs.

## Evidence

- `ruff check` and `ruff format --check` on `scripts/sdlc.py`, `tests/test_readiness.py` and `tests/test_skills.py`: clean.
- `factory.py check 689`: green, ending `✔ Validation passed`. A second run said this code had already passed a check, so nothing ran.
- `git grep -n "real repl\|invented repl\|agent-written text"`: only the three files I rewrote now say the rule (plus an unrelated test comment).
- `git grep` for `candidates` across `docs`, `README.md`, `skills` and the factory README: no other place lists the candidate keys.

I rewrote the check the read-only list refused, "The feature map has an entry for the skills' cases". It now passes on `docs/FEATURES.md`, and it fails when pointed at `docs/REFERENCE.md`, which has no such entry.

The old command was `grep -qF "**\`skills' cases\`**"`. It needed double quotes because the term contains an apostrophe, and the backslashes inside them are what the list refuses. The new command is in single quotes, with `.` standing in for the apostrophe:

```sh
grep -qE '^- \*\*`skills. cases`\*\*: ' docs/FEATURES.md
```

Starting the pattern at `^- ` means it matches only an entry line in the map, not the term mentioned in passing.

The other check, "The slow gate's paragraph points to `[cases]`", was already in single quotes and is unchanged. Only `checks.md` in the change's folder was edited, so the green gate from the first round still holds, and I didn't run the suite again.

## Evidence

`sh -ec` with the new grep on `docs/FEATURES.md`: passed. The same grep on `docs/REFERENCE.md`: failed. `git status --short`: the code files from the first round, plus the change's folder, which holds the only edit this round.
