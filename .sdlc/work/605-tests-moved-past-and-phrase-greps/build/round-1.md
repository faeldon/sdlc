I built the phrase-grep warning, folded in the spike nit, and went through the ten flagged test files. The full gate passed when run bare, with nothing edited after it; the evidence error came from my earlier runs of it, the bare one that went red and the later ones with a pipe or redirect.

## What was built

**1. The warning** (`scripts/sdlc.py`)
- `acceptance()` now warns about a check that greps a phrase of two or more words in a `.md` file without joining the file's whitespace first. That covers:
  - a grep naming the file, or reading it by `<`
  - `git grep`
  - a pipe fed the file by an earlier stage, with no `tr` in between
- The warning names the fix, `tr -s '[:space:]' ' '`. Like the `merge-base` warning, it never refuses.
- A check showing both shapes gets one warning naming both. The landing keeps only one warning per check (`landing.warnings_by_check()`), so this way neither is lost and `landing.py`, a sensitive path, stays untouched.
- Tests: `test_a_phrase_grepped_line_by_line_in_a_doc_is_warned` (15 cases: 8 that warn, 7 that don't) and `test_a_check_with_both_shapes_gets_one_warning_naming_both`, both in `tests/test_acceptance.py`.
- The two docs that list what gets warned now include it: `docs/REFERENCE.md` (*Acceptance checks*) and `plugins/factory/README.md` (the landing question), plus `factory.check_warnings()`'s docstring.

**2. The nit** (`tests/test_factory_spike.py`): the no-path check now runs over the whole row, `why` included. The landed test already ran `_no_path` on `why` alone on the next line, so the nit was mostly covered already. This makes it one check over the whole row.

**3. The ten tests**, one line each:
- `test_prompts.py`: **rewritten**. The `PROSE` entry "Verify landing round" had checked nothing since a rename; the prompt now says "Arbitrate landing round". I swapped it, and the test now fails on any entry that no prompt file still sends. I also corrected an overclaiming docstring.
- `test_factory_sweep.py`: **rewritten**. `test_the_loop_never_reads_owed` couldn't see `run_records.owed()`. It didn't parse `run_records.py`, and it dropped `x.owed()` because `loop_state` has a local variable named `owed`. It now parses that file and never treats an attribute call as a local.
- `in_process.py` (with its test in `test_land.py`): **rewritten**. Four `RESET` entries for `board` were skipped on every call, because `sdlc.py` never binds `board`. They moved to `EXEMPT` with the reason, and a new assertion fails on any `RESET` module that `sdlc` doesn't bind. The docstrings now name `train._run_*` instead of `landing._run_*`. All 16 tests in its real-process list still exist.
- `test_factory_seed.py`: **rewritten**. The notes allowlist held 8 names whose code no longer mentions the notes. They're removed, and the list is now held to exactly the code that does. The held-seed test now asserts its "no builder" claim (only the spec-writer's session runs), and the Fable docstring is corrected.
- `test_metrics.py`: **merged and docstrings fixed**. The REFERENCE.md half of `test_every_lead_cause_field_is_documented` repeated the stricter 507 R7 test, so it now checks only the module's contract and `idle_split=failed`. Docstrings that gave stale cause counts were reworded.
- `test_deploy.py`: **kept**. One docstring said `pending` where the code writes `deploying`. Its overlap with `test_deploy_lifecycle.py` stays, because these tests also check the record and the log.
- `test_patch_round.py`: **kept**. One docstring claimed "the kept lines", which `test_prompts.py`'s patch case covers; it now points there. One gap went to `notes.md`.
- `test_factory_depth.py`: **kept**. One docstring overclaim is fixed. The partial duplicate stays, because its other half is distinct.
- `test_lifecycles.py`: **kept**. It picks up every lifecycle table by name, so the tables added since are covered.
- `test_patch_lifecycle.py`: **kept**. `PATCH_LIFECYCLE` hasn't changed, and its stand-ins are still called.

**Proving the tests can fail** (each change put back afterwards):
- **The warning**: I made `_greps_a_phrase` return `False` at once. The phrase and both-shapes tests failed on their warning assertions, 9 of 16.
- **The nit**: I appended the main checkout's path to `why` in `factory.py`. `test_a_spike_row_holds_only_names_and_numbers` failed at the whole-row `_no_path`.
- **Sweep**: I added `factory.run_records.owed(folder)` to `loop_state`. The test passed before the fix, then failed after it with `['owed', 'read_owed']`.
- **Prompts, in-process, seed**: each new assertion first went red against the stale entries ("Verify landing round", `['board']`, `{'_notes', '_task'}`), then green once those were fixed.

**Tests run by name**: all 10 touched test files, 1137 passed. The first full check failed once, in `test_every_git_call_gets_git_env`: my `words[:1] == ["git"]` read as a git command line written but never run. I reworded it, reran that test and `test_acceptance.py` (67 passed), then the full check, green.

**`plan.md`**: written for this Tier 1 change, since it reaches past a couple of files, and still matches what was built. **`notes.md`**: four unticked lines:
- no test says whether a patch round's gate may run `round_remote`
- the PowerShell claim in `test_metrics.py` is only exercised as Bash
- `EXEMPT["_GIT_MEMO"]` covers `sdlc.py`'s own `_GIT_MEMO` only because the names match
- the deploy's "its lock couldn't be taken" reason is never asserted

- DECISION: [default] One warning line per check carrying both shapes, rather than two lines? Going ahead with one line unless told otherwise.
  - OPTION: one line, both reasons joined — the landing shows both without touching `landing.py`; the line is longer
  - OPTION: two lines — simpler to read; the landing drops the second (`setdefault`) unless `landing.py`, a sensitive path, changes
  - WHY: the intent asks for one warning per check, and the landing keeps one per check
- FINDING: the new warning, like the `merge-base` one, is a risk signal at the landing, so a factory change with a phrase-grep check no longer lands without the person's yes. A wrong match costs that one question.
- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 605
```
