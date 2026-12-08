VERDICT: CHANGES

- CHANGE: plugins/factory/skills/land/SKILL.md:146: the "fullest" question still says "its undone notes carried or dropped", but `land_question()` words it "its undone notes carried, filed as bugs or dropped" when an undone note is a bug. The intent's Outcome says the fullest question reads as `land_question()` words it today.
- DECISION: [blocking] Should the new rerun sentences in `guide/process.md` and `docs/FEATURES.md` say when the factory landing actually reruns the checks? Both say it reruns them "before its commit and again as stacked", as the intent words it, but the code doesn't always do either. Recommend qualifying both.
  - OPTION: qualify both, for example "reruns it through `factory.py accept` before its commit unless it already passed on the build as it stands, and again on a change the train moves" — matches the code and still passes the guide and feature-map checks; a longer sentence that goes beyond the intent's wording
  - OPTION: keep the intent's wording — short, and the same shape as the landing's question; a host reads that a rerun happens before the commit when a passed precheck means none does
  - WHY: the intent's purpose is that readers learn what the code does

## Notes

**Where the "before its commit and again as stacked" wording differs from the code**
- **Before the commit:** `_land_readiness()` asks for `accept` only when the latest attempt on the build as it stands isn't `PASS`. A passed `precheck` therefore means nothing reruns before the commit. `test_land_question_says_checks_passed` asserts this and passes, and the land skill's Step 3 says the same.
- **As stacked:** from reading `landing.py` and `land_round()`, not from a run: the train reads `accept` only for a change that has a landing round. A change that never moved, with no earlier round, gets none.

**What matches the intent**
- **Land question:** I generated the fullest form from `land_question()` and compared it with the skill's copy, leaving out the skill's parenthetical about passed checks. Apart from the name placeholders, the only difference is the bug-note wording above. "its slow gate" and the cases' approval clause both match.
- **Unread cap:** the script can also add ", not counting an unread scope's unknown cap" after the total. The skill's copy leaves that variant out. It could be added in the same edit.
- **Docstring:** `_run_check()`'s now reads as the intent asks. The other `_sh()` runs in `factory.py` are in `_run_setup()` and the screenshot serve and shoot code.
- **Setup record and tests:** `drift` reports nothing under `breaking`, `refresh` or `report`. `test_feature_map.py` and `test_defaults.py` pass (139 tests). The round's gate record, `build/round-1.gate.md`, is green with `Scope: round`.

**`checks.md`, read and not run. I expect all four to pass:**
- **`_run_check()`'s docstring:** both new phrases are present once whitespace is collapsed, and the old "one place" phrase is gone.
- **Feature map:** the `checks.md` entry line names `factory.py accept`.
- **Process guide:** the Acceptance bullet contains "reruns it through `factory.py accept`".
- **Land skill:** the "slow gate … skills'" text is present and "its build check run once" is gone. The CHANGE above doesn't affect this check.

## Evidence

$ uv run --group dev python <tmp>/tmp.tbdh5uedjc/q.py "$PWD"
$ uv run --quiet --script scripts/sdlc.py drift
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_feature_map.py tests/test_defaults.py
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_land_question_says_checks_passed
