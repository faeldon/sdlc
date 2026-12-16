Both fixes are built and every test that touches them passes. The one full run I did failed on two tests in a file this change doesn't touch, so the script's gate is the first full-suite result. Nothing is committed.

**What failed in the full run** (`factory.py check 402`: 6321 passed, 2 failed, 62 skipped): both cases of `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`. The test reads `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the environment, and an agent session like mine sets both (420000 / 900000). With both unset it passes (3 passed). The gate may hit the same leak if it runs with those variables set. I left a `- [ ]` follow-up in `notes.md`: the test should clear both variables first.

**The hook refusal, captured for real.** I ran three short `claude -p --output-format stream-json` sessions in a temp dir with a `PreToolUse` hook on `Bash`. Whether the hook denies by its JSON reply or by exiting 2, the result is an error that starts `PreToolUse:Bash hook error: <the hook's reason>`. The exit-2 form puts `[<hook path>]: ` before the reason. One session ran `find scratch -name "*.txt" -exec ls {} \;` and then had `rm -rf scratch` refused; it is trimmed and pinned as `tests/fixtures/stream-hook-refusal.jsonl`.

**Slices built:**
1. **Hook refusals** (`evidence.py`): a call with no exit whose reason starts with those words is recognised as a hook's refusal, kept separate from the harness's own refusals.
   - Cited with `! ` in front, it passes for every role.
   - Cited plainly, it is a problem for every role, with new wording ("a hook refused its last run before it started") that quotes the hook.
   - A citation that is only one part of a refused call never passes.
2. **Doubled backslashes**: a citation that matches nothing as written, not even a refused run, is tried once more with each `\\` read as `\`. It goes one level and one way only: a citation that matches as written is judged as written.
3. **Mend cause, briefs and docstring**:
   - There is a new mend cause, `hook-refused`, in `factory.py` and in `scripts/factory_records.py`'s copy.
   - `builder.md`, `reviewer-behaviour.md` and `resolver.md` now say to put the `$ ` lines in a fenced block, as typed, and to cite a hook's refusal as `! <command>`. They no longer say "a command a hook refused is no `$ ` line".
   - The module docstring states both rules.

**One departure from the Approach:** the record isn't given a new reason text. The hook's own words are already the recorded reason, so they're recognised when the evidence is judged. That way the records from #395, which can't be rewritten, read the same as new ones. `plan.md` says this.

**Tests added**, all in `tests/test_evidence_record.py`:
- `test_the_fixture_holds_a_real_hook_refusal`: the fixture's refused call is read as a hook refusal, and not as one of the harness's.
- `test_a_hook_refused_call_cited_negated_passes`: `! rm -rf scratch` passes, for the builder and the behaviour reviewer.
- `test_a_hook_refused_call_cited_plainly_says_a_hook_refused_it`: a plain citation is one problem in the new wording.
- `test_a_hook_refused_part_never_passes`: a `! ` citation of one part of a refused call is still a problem.
- `test_a_doubled_backslash_citation_is_judged_against_its_run`: the doubled form passes, one matching nothing either way is reported as never run, four backslashes don't match one, the fallback is one-way, a citation that matches as written keeps its red run, and a doubled citation of a harness-refused call says so.

**Tests extended:**
- `test_the_evidence_prompts_ask_for_citations` covers the new brief wording.
- `test_the_mend_markers_are_the_evidence_wordings` covers the new wording.
- `test_each_mend_cause_comes_from_its_own_stop` covers `hook-refused`, through a new case in `tests/test_factory_agent.py`.
- `tests/test_skills.py`'s `_evidence_commands()` now reads the briefs' example, whose `$` lines are fenced inside a four-backtick block.

All seven new or extended tests failed first, for the expected reasons. The two `test_skills.py` tests failed after I changed the brief examples, until I fixed the parser.

**Named runs:**
- The new tests plus the mend-cause and brief tests: 27 passed.
- `test_evidence_record.py`, `test_evidence.py`, `test_modules.py`, `test_factory_agent.py`: 384 passed.
- The docs, skills, depth, defaults, nothing-local, retro and prompts files: 1209 passed and 2 failed. The two were the example-parser failures, now fixed (2 passed).
- ruff check and format are clean.

`plan.md` was written first and updated to say what was built. No decisions were raised.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py tests/test_factory_agent.py -k "hook or doubled or prompts_ask or mend_markers or mend_cause or response_of_its_own or behaviour_brief"
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_evidence_record.py tests/test_evidence.py tests/test_modules.py tests/test_factory_agent.py
$ uv run --group dev pytest -q -p no:randomly tests/test_skills.py -k "whole_suite_to_the_gate or resolver_runs_the_conflicts"
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_evidence_record.py tests/test_factory_agent.py
$ uv run --group dev ruff check tests/test_skills.py tests/test_evidence_record.py plugins/factory/scripts/evidence.py
$ uv run --group dev ruff format --check tests/test_skills.py tests/test_evidence_record.py plugins/factory/scripts/evidence.py
```
