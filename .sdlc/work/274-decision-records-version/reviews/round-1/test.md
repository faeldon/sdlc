VERDICT: PASS

Every requirement has a test that fails without it. I mapped each one by reading the diff and the gate record, and ran no tests myself.

## Notes

**Requirement coverage**
- R1: `test_a_decided_line_carries_the_version_approved` covers each case the spec lists. That includes autopilot's line, a settled, superseded or open line, a look, a version with spaces (`fig v12`) and one with no space after `@` (`@v12`). It also pins `answer` as the whole text. `test_a_ledger_without_alternatives_reads_as_before` gains `"version": None`.
- R2: the test builds the same ledger twice, once plain and once with ` @ v2`, and compares the reading. It compares `LEDGER_RE` matches, `read_ledger()`'s other keys, and `fr.reading`, `open_ledger` and `confirmed_defaults`. It also checks that the upgrade and move regexes still match.
- R3: the test covers a builder default kept `@ v3`, which gives `ship`, and a reviewer default kept `@ v3`, which is still checked by `unbuilt_defaults` and gives `rebuild`.
- R4 and R8: the test checks the version text and the `- VERSION:` request. It also compares an unversioned `decided` prompt with its recorded copy. Three new recorded copies cover the new parts.
- R5: the test renders all six builder prompts (build, restart, upgraded build, fix, rework, decided). It feeds the ledger in reverse order and expects id order. It also checks that the review, arbitrate and approve prompts don't get the part. The no-version test compares four prompts with their recorded copies and checks the other two for absence.
- R6: four parametrised cases (another, none, same, fenced). The round-3 report is outside the bound, and the round-1 report checks that the newest one wins.
- R7: the test covers the full reviewer set (only `code` is told), a light set without `code` (only `security`, the first in `REVIEWERS` order) and a round with no mismatch (the recorded copy).
- R9: the test reads the five files with whitespace collapsed. The gate's `tests/test_skills.py` run passed.

**Gate:** `build/round-1.gate.md` says `GATE: PASS`, from `./check.sh`, exit 0, tree unchanged. I did not run the suite again. That file's tail shows only plugin-validate output, so I have no test count to quote.

**Checks:** there is no `checks.md`, and none is needed. Every requirement is covered by a suite test.

- NIT: tests/test_factory_decisions.py: `version_mismatches()` has a comment about `round-10` sorting before `round-2`, but no test uses two-digit rounds, so removing that guard wouldn't fail anything. Add a case with `round-2.md` and `round-10.md` {tests S low}
- NIT: tests/test_prompts.py: `_task_prompt()`'s review branch picks reviewers from `(state.get("answered") or state)["reviewers"]`. The "answered" state path is never exercised in a test, so a reviewer could be told twice or not at all in that state without a test failing {tests S med}
