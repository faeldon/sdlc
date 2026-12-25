I've built 570 and left it uncommitted, and this time the full gate ran and passed: 9,912 tests passed and 89 were skipped, ruff passed, and both `claude plugin validate --strict` runs passed. I edited nothing after that run. All 14 requirements are in, and every cited command below was rerun on its own, unpiped.

**Slices built** (all skill prose, tests, a new eval case and docs; `scripts/sdlc.py` has no diff)
1. **Filing a split** (R10): Step 5 writes every entry to one file and passes `--notes` once per entry, so one `inbox-commit` makes a single `File <id>, <id>` commit. A new test, `test_a_split_s_after_line_names_a_sibling_filed_with_it`, checks that a sibling's id on an `After:` line works.
2. **The split's draft and question** (R8, R9): Step 3 drafts a split only after a grilling or a discussion. All ids come from one `next-entry --count <n>`, each seed has its own notes, and an `After:` line appears only where one seed truly waits on another. Step 4 gets the two questions for several ideas and the preview clause; the two single-entry questions are unchanged.
3. **The grant** (R5): `Agent(Explore)` is added, and nothing else.
4. **The grilling** (R1–R4, R6, R7, R14):
   - The new side file `skills/idea/grill.md` holds the rounds, the Explore lookups and the stop rules.
   - Step 1 offers the grilling on the three named signs.
   - Step 3's notes table gets a row for a grilling, which keeps the person's decisions, facts looked up and still-open decisions apart.
   - `NOTICE` gets the credit line.
5. **The eval case** (R11): `evals/idea-grill/`, plus its entry in `STOP_CASES`.
6. **Description and docs** (R12, R13): the description, `docs/FEATURES.md`, `docs/PROCESS.md`, `README.md` and `docs/REFERENCE.md`.

**Proving each test can fail** (broken, seen red on its assertion, put back, green again)
- R5: replacing `Agent(Explore)` with plain `Agent` turned `test_idea_grants_explore_alone` red at index 3.
- R6: adding `` `inbox-commit` `` to `grill.md` turned `test_the_grilling_writes_nothing_and_asks_no_dialog` red on `inbox-commit`.
- R8: replacing `next-entry --count <n>` with "`next-entry` once per seed" turned `test_idea_files_a_split_behind_one_question` red on the `--count` assertion.
- R9: dropping `<n>` from the several-ideas question turned the same test red on that question.
- R10: making `_seed_state()` return `ready` where it returns `waiting` turned the new split test red (`'ready' == 'waiting'`).
- R11: changing `never-inbox-commit`'s `max` to 1 turned `test_a_stop_case_keeps_every_never_write_grader[idea-grill]` red (`(0, 1) == (0, 0)`).
- R1 is also covered by the existing side-file test.
- R1, R2, R3, R4, R7, R8 (the prose part), R12, R13 and R14 are checked by sections of `checks.md`, so they needed no broken run. All nine pass through `sdlc.py accept 570`.

**Tests run:**

| Run | Result |
|---|---|
| The new split test | 1 passed |
| idea and side-file tests in `test_skills.py` | 54 passed |
| The 5 tests the spec names | 6 passed (one has two variants) |
| Feature-map and notes tests | 38 passed |
| `test_skills.py`, `test_evals.py`, `test_nothing_local.py`, `test_feature_map.py`, `test_output_checks.py` | 774 passed |
| Ruff check and format on the three edited test files | clean |
| Full gate (`factory.py check 570`) | 9,912 passed, 89 skipped |

**Plan:** `plan.md` now holds the plan. After the build I added one line to it, for an edit the spec didn't ask for. `docs/CONTRIBUTING.md` said a skill's side file is read only when the script says so, but `grill.md` is read when the person says yes, so that row now names both cases. The docs search found no other list to update: no doc lists the eval cases, the users of `--count`, or Explore's users. `notes.md` holds nothing.

**Two calls of mine to check:**
- **A partial reply in a round.** If the reply answers some numbered decisions with no `yes`, I have the decisions it didn't answer asked again in the next round; the spec doesn't say what happens to them. I chose not to treat silence as a yes, so a recommendation is never recorded as the person's decision without one.
- **The `NOTICE` credit.** It names "Matt Pocock's grilling skill", as the register entry does, with no link and no claim about its licence, since I couldn't check either.

- UNTESTABLE: none
- PERSON: R11: run `sdlc.py run-cases --case idea --case idea-grill` (paid) and check `idea` still ends at its filing question with no offer, and `idea-grill` ends at `Grill it before filing?` with nothing written, the maintainer
- PERSON: try the grilling in a `claude --plugin-dir <path-to-clone>` session on a thin, many-part idea, then answer no once, as the spec's Verification lists, the maintainer

## Evidence

```
$ uv run --group dev pytest -q tests/test_bugs.py -k "split_s_after"
$ uv run --group dev pytest -q tests/test_skills.py -k "grants_explore_alone or grilling_writes_nothing or split_behind_one_question or side_files or idea"
$ uv run --group dev pytest -q "tests/test_evals.py::test_a_stop_case_keeps_every_never_write_grader[idea-grill]" "tests/test_evals.py::test_a_judgment_grader_reads_the_whole_reply[idea-grill]" tests/test_evals.py::test_the_cases_are_read_with_their_tags tests/test_bugs.py::test_inbox_commit_names_where_the_notes_go tests/test_bugs.py::test_a_split_s_after_line_names_a_sibling_filed_with_it
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_bugs.py -k "notes or split or feature or map or process"
$ uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_evals.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_output_checks.py
$ uv run --group dev ruff check tests/test_skills.py tests/test_bugs.py tests/test_evals.py
$ uv run --group dev ruff format --check tests/test_skills.py tests/test_bugs.py tests/test_evals.py
$ uv run --quiet --script scripts/sdlc.py accept 570 > /dev/null
$ claude plugin validate --strict .
$ ! git grep -n -- "--count" -- docs README.md
$ git grep -n "Explore" -- docs README.md AGENTS.md
$ git grep -n "batch\.md\|drafts\.md\|insights\.md" -- README.md docs AGENTS.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 570
```
