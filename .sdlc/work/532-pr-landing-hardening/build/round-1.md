532 is built and uncommitted: all 18 requirements are in, and every test I ran passes. I haven't run the whole suite, so that's left to the gate. The handoff tests found no fault in close, but they showed one claim in the spec to be wrong (see the finding below).

**Slices**
1. **The pull request's text:** the GitHub tracker's new `defused()` puts backticks round any issue reference that follows a closing keyword. `_pr_text()` runs the intent and the findings through it, then adds the `Closes #N` lines on top.
2. **A dropped change that merged:** `_landed_drop()` prints a reset to the commit before the drop, and first lists any later commits you'd want to keep. If the drop was never committed, it says to undo the edit to `intent.md` instead.
3. **Finishing after a stopped refresh:** `--unrecorded` reads the branch's tip at `verify` and moves the branch only from that commit.
4. **The handoffs:** two tests run a real close in a scratch copy of the plugin's repo.
5. **`pr-check`:** a new advice line, `merged branches deleted`, read in the same GitHub call as before.
6. **Setup and docs:** setup mentions `[git] land = "pr"` and offers `pr-check`, within its 150 lines. To fit, I shortened some of its existing wording. `docs/REFERENCE.md` and `docs/CONTRIBUTING.md` are updated.

**Broken on purpose, one line per requirement**
- R1: I dropped `GH-12` from the pattern, and `test_no_closing_pair_survives_defusing` went red.
- R2: I skipped `defused()`, and `test_the_prose_closes_nothing` went red with issue 12 closed.
- R3: I kept only the change's own number, and `test_what_the_change_closes_still_closes` went red.
- R4: I let a keyword match inside a word, and `test_prose_with_no_pair_is_sent_as_it_is` went red on "prefixes #12".
- R5: I reset to the proposed commit, and `test_a_dropped_change_that_merged_keeps_what_was_shipped_since` went red.
- R6: I reset to the drop itself, and `test_a_dropped_change_that_merged_is_put_back_and_finished` went red.
- R7: I stopped listing later commits, and `test_commits_after_the_drop_are_named_before_the_reset` went red.
- R8: I used the record's commit as the old value, and `test_unrecorded_finishes_after_a_refresh_that_stopped` went red at both stops.
- R9: I gave no old value, and `test_a_commit_after_unrecorded_verified_is_never_lost` went red.
- R10: I removed the second handoff when proposing, and `test_the_plugins_own_pull_request_is_proposed_through_both_handoffs` went red.
- R11: I dropped `--approved` at the second handoff, then `--unrecorded` at the first. `test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs` went red each time.
- R12: I took `--approved` off one command, and `test_a_pull_request_s_question_is_the_script_s` went red.
- R13: I reported "off" as unknown, then counted advice in the exit code. `test_pr_check_s_advice_never_fails_it` went red each time.
- R14: I added a second GitHub call, and `test_pr_check_on_a_repo_that_is_ready` went red.
- R15 and R18: proved by `checks.md`, so no broken run is needed.
- R16: I gave setup a `pr-check` rule, and `test_setup_never_allows_pr_check` went red.
- R17: I sent a local close down the pull request path, and `test_a_local_close_stays_local` went red.

**Test runs**
- Pull request and lifecycle tests: 283 passed, 1 skipped.
- Adoption, archive and push tests: 245 passed. I reran the 25 adoption tests after a last edit to that file, and they passed.
- Skill, module, Windows, local-names, defaults and feature-map tests: 1217 passed. An earlier run caught new test helpers writing text without `newline=`, now fixed.
- I didn't run `tests/test_sdlc.py`, which the spec's Verification lists.

**`plan.md`** now says how R11's test departs from the spec. **`notes.md`** has one open item: a link whose text is words, "fixes [the crash](issue URL)", isn't quoted, and only GitHub can show whether it closes the issue.

- FINDING: R11 says dropping either flag at either handoff makes the child refuse. That's wrong for `--approved` at the second handoff: the first script has already recorded the yes, so the second finds it there. Close behaves correctly, and the test compares the arguments each script receives, so it still catches a lost flag.
- PERSON: in a throwaway repo, merge a pull request whose body says "fixes `#1`" and check issue 1 stays open; try "fixes [the crash](the issue's URL)" in the same body, the maintainer

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_pull_request.py tests/test_proposal_lifecycle.py
$ uv run --group dev pytest -q -n 1 tests/test_adoption.py tests/test_archive.py tests/test_push.py
$ uv run --group dev pytest -q -n 1 tests/test_adoption.py
$ uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_defaults.py tests/test_feature_map.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 532
$ ! git grep -nE "auto_merge, (signed_in, )?why\}., each|merge commits turned off, and" -- docs README.md scripts skills plugins
```

The gate's one failure is fixed, and it was in the test suite's bookkeeping, not in how close behaves. The other 7387 tests in that run passed. I haven't rerun the whole suite; the gate will do that.

**What it showed:** `test_no_function_that_decides_by_a_stage_is_left_out` requires every function that reads a change's stage to be listed in `tests/test_stage_lifecycle.py`. My new `_landed_drop()` reads it and wasn't listed. I hadn't run that file in round 1.

**What I did:** I added `closing._landed_drop` to the group of functions that ask only whether a change is `dropped`, which is all it asks. The same file checks that claim against the function's source. No script, skill or doc changed this time.

**Checks:** all 52 tests in that file pass, and lint and formatting are clean. The gate's red run stands as this test's failing run. No requirement's code changed, so round 1's broken runs still hold.

**`plan.md`** now lists `tests/test_stage_lifecycle.py` among the files changed. `notes.md` is unchanged, and I have no new decisions or findings.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_stage_lifecycle.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
