The change is built, uncommitted, in the 322 worktree. The evidence check no longer stops a change for a command the harness refused before it started, or for a `cd <path-to-clone> && …` citation of a command the session ran from its own checkout after a trip to a scratch folder. 636 tests pass across the four test files the spec names, and lint and format are clean. I didn't run the full suite; the gate will.

## Slices built

1. **Refused runs (R1–R5).** `evidence.py` now has a list of the harness's two refusal wordings and `_refused()`, which matches a call only when it has no exit and its reason starts with one of them. A refused call is no longer counted as a run, so a command is judged by its latest run that actually started. A command the harness refused every time is still a stop, with a new message, `CITED_REFUSED`: it names the latest refusal and says to run the command again in a response of its own, with no other call beside it. The record format and the code that writes it are unchanged.
2. **A `cd` home after a trip (R6).** `_home_calls()` replaces `_stayed()`. Each `## Run` starts at home. A call that moves elsewhere leaves home, and a later call is back home only when the harness's last output line is `Shell cwd was reset to <own>` or it moved only home. A `cd <home> && X` citation is judged only against the calls that ran at home. 305's two `cd` tests pass unchanged.
3. **Mend cause (R7).** There is a new `refused` cause, placed before `other`, in both copies of `MEND_CAUSE_NAMES` (`factory.py` and `factory_records.py`). `MEND_MARKERS` checks `CITED_REFUSED` ahead of the never-ran and no-exit wordings.
4. **Prompts and docs (R8).** `builder.md` and `reviewer-behaviour.md` now tell the agent to send each command it will cite in a response of its own, and to rerun a refused one that way. The builder's old "(run in the background, or refused)" now reads "(run in the background, or no result came)". I also updated the factory README's *Shown, not said* and the `evidence.py` docstring (*The judgement*, *A `cd` home*, and a new *Refused runs* paragraph).

## Tests added (all in `tests/test_evidence_record.py` unless noted)

| Requirement | Test | What it proves |
|---|---|---|
| R1 | `test_a_refusal_is_only_the_harness_s_words` | Only the two wordings, with no exit, count as refused. A timeout, "no result came", a background run, unknown errors, and calls with exit 0 or 1 that print the words do not. |
| R2 | `test_a_refused_run_is_no_run_for_judging` | 2026-12-08-19's stream shape, read through `session_calls()` and the record: green then refused twice passes. Red then refused gives `its last run exited 1` for the builder and no problem for the behaviour check. |
| R3 | `test_a_citation_only_refused_says_to_rerun_it_alone` | The new `CITED_REFUSED` message names the latest refusal, says "in a response of its own", and contains neither the never-ran nor the no-exit wording. |
| R4 | `test_a_run_that_started_with_no_exit_still_counts` | A green run followed by "no result came" or a timeout is still `CITED_NO_EXIT`. It passed before the fix too, as a guard against loosening that rule. |
| R5 | `test_judging_never_rewrites_a_record` | The record's bytes are unchanged after judging, and a refusal is written as `Exit: none (<first line>)`. |
| R6 | `test_a_cd_home_after_a_trip_elsewhere` | Cases (a)–(e), in a real worktree, with neutral `/opt/scratch/host`. |
| R7 | `test_each_mend_cause_comes_from_its_own_stop[refused]` (`tests/test_factory_agent.py`, via a new `_stop("refused")`), an added assertion in `test_a_mend_cause_of_no_known_shape_is_other`, and `CITED_REFUSED` added to the mend-markers test | The `refused` cause comes from a refusal stop and from its own marker. |
| R8 | `test_the_evidence_prompts_ask_for_a_response_of_its_own` | Both prompts contain "in a response of its own" and "refused before it started". |

`tests/test_modules.py`'s `EVIDENCE_NAMES` gains `REFUSED_BEFORE_RUN`, `_refused`, `_refused_why`, `CITED_REFUSED`, `CWD_RESET` and `_home_calls`, and drops `_stayed`.

Before the fix, R1, R2, R3, R5, R6 and R7's tests failed for the expected reasons (no `_refused`; a refusal judged as `CITED_NO_EXIT`; the trip read as `CITED_NEVER_RAN`; `refused` mapped to `other`).

## Named test runs

- The four spec files with `-n 4`: 636 passed.
- The portable tests of the three touched test files: 241 passed.
- `ruff format --check` and `ruff check`: clean.

## plan.md

Written before the code. The only departure is a small helper, `_refused_why()`, which finds the latest refused run of a citation, or of a home-led citation's command after its `cd`. The plan now names it.

## notes.md

Nothing left there.

## Decisions

None raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py
$ uv run --group dev ruff format --check . && uv run --group dev ruff check .
$ uv run --group dev pytest -q -m portable tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py
