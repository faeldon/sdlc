I've addressed all six kept changes and the three nits from round 1. On a fresh run in this session, the touched test files all pass (817), and lint and format are clean. I didn't run the whole suite; the gate runs it again on this build.

**Kept changes:**
- **code, an inconclusive host run looked like a pass at the landing:** a new `_case_record()` reads the run's `scope.json`, the same file `_case_failures()` already read, so the landing now sees `inconclusive`. When it is set:
  - the change's cases show `- inconclusive: no case failed, run in <run>`;
  - its signals say `skills' cases inconclusive: …`;
  - `land_question()` adds the "approved as shown" clause, as for a failed or skipped case.

  The new test `test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown` failed (`KeyError: 'inconclusive'`) before the fix. Two existing tests compare the whole cases part, so they now also expect `"inconclusive": False`.
- **code, `plugins/factory/skills/land/SKILL.md` lines 102 and 175:** the cases step before the question now runs for a change whose `cases` has a `scope` or an `unread`, and so does the catch-up bullet after the yes. The `cases` field list around line 69 now names `unread`, and `inconclusive` too.
- **test, the R2 test that couldn't fail:** it now keeps whole lines rather than splitting on "run", and is parametrised over scope-only and run-only. It also checks the half table parses with `tomllib`, and that `load_config()` gives the half-set warning. I loosened the rule in `_host_cases()` for one run to confirm both cases then fail, and put the file back.
- **docs, `REFERENCE.md` `{out}`:** it now says the folder already holds `run-cases`' own `scope.json` and nothing else, which `run` leaves in place and never counts as an earlier run.
- **docs, `skills/ship/SKILL.md`:** the `cases` bullet now covers either suite (`evals/` or a host's `[cases]`), the `unread` case, when Step 1 runs them, and that `available: false` means the repo has neither. Ship's skill has a 488-line budget: the longer bullet first took it to 490 and failed the budget test, so I cut it back to two lines.
- **docs, the land skill's lines 69, 102 and 175:** the same edits as the second item.

**Nits:**
- The `{out}` wording is covered by the REFERENCE.md fix above.
- The new `test_an_unread_scope_is_shown_before_the_yes` checks that the person sees the `- scope unread: exit 1` line in `land-check`'s `shown`. It passed as soon as I wrote it, because that line was already built in round 1; the test now protects it.
- The `### Your own skills' cases` subsection now comes after the general paragraphs on running host commands, just before `### Risky paths`. I also rewrapped the lines in that area that ran past 100 columns.

**Tests:** `tests/test_skills.py` passed 514. The run over the land, host-cases, skills, feature-map, evals, registry and nothing-local test files passed 817. Ruff check and format check are clean.

`plan.md` now lists the round-2 landing and skill edits. Nothing was added to `notes.md`, and I have no new decisions to raise.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_skills.py
$ uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_host_cases.py tests/test_skills.py tests/test_feature_map.py tests/test_evals.py tests/test_registry.py tests/test_nothing_local.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
