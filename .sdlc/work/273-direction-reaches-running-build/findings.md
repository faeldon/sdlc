# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

## F1. [nit] [correctness] a `direct` before `approve` when rounds are exhausted adds a build round beyond `run["rounds"]`.

plugins/factory/scripts/run_state.py:307: a `direct` before `approve` when rounds are exhausted adds a build round beyond `run["rounds"]`. The spec allows it, but the reply gets no matching review. Say in the README that this is deliberate.

Evidence: plugins/factory/scripts/run_state.py:307
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `record_directed` returning False (an OSError while vouching) leaves the direction undelivered, so `direct` repeats until the run's retry limit.

plugins/factory/scripts/factory.py:6986: `record_directed` returning False (an OSError while vouching) leaves the direction undelivered, so `direct` repeats until the run's retry limit. A one-line comment saying this is intended would help.

Evidence: plugins/factory/scripts/factory.py:6986
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] `test_autopilot_holds_a_change_at_direct` fakes `run_step` wholesale, so it proves the hold text but not that no agent step is reachable from `direct`

tests/test_autopilot.py: `test_autopilot_holds_a_change_at_direct` fakes `run_step` wholesale, so it proves the hold text but not that no agent step is reachable from `direct`

Evidence: tests/test_autopilot.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] plugins/factory/README.md:~408: the "never asked again" paragraph says the builder is "told the answer by the `direct` step".

plugins/factory/README.md:~408: the "never asked again" paragraph says the builder is "told the answer by the `direct` step". The table row says `direct` is also the step for a fresh direction. This is consistent, but a reader scanning the table might miss the answered-again case.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [important] [correctness] 273's stand-in builder sessions give no evidence stream, so three of its tests stop against today's main.

Since 280 landed, a builder reply is judged only on its session's evidence record, and a stand-in
session that returns no stream leaves none: `test_verdicts_names_direct_for_an_undelivered_direction`
and `test_a_blocking_reraise_resumes_the_builder_with_the_answer` read `stop`, not `gate`, and
`test_a_direction_written_mid_run_is_in_the_next_builder_prompt` is refused its second rework. Fixed
in the rebase: `_session()` and `_prompts()` return `said_calls()` of their reply as the stream, as
280's own stand-ins do.

Evidence: tests/test_factory_loop.py:2212, tests/test_factory_agent.py:1587
Class: a test that held on its base and not on today's
Disposition: fixed

## F6. [important] [correctness] The recorded `decided-version` prompt copy predates 273's sentence.

`test_every_prompt_matches_its_recorded_copy[decided-version]` fails: the prompt now carries 273's
"Every other ticked line in decisions.md is settled: build on it, never raise it again." and the
copy, recorded by a change that landed after 273 was built, doesn't. Fixed in the rebase by
re-recording (`SDLC_RECORD_PROMPTS=1`); only that copy changed, by that sentence.

Evidence: tests/prompts/decided-version.txt:1
Class: a recorded copy left stale
Disposition: fixed

## F7. [important] [correctness] The acceptance check greps two phrases the rebase rewrapped across lines.

The resolution joined 273's directed records with `main`'s answered records in AGENTS.md's factory
paragraph and `run_state.py`'s docstring, keeping both, and the rewrap split the phrases the last two
`grep -q` lines look for. Fixed in the rebase: those two read the file with its newlines turned to
spaces (`tr '\n' ' ' < <file> | grep -q …`), the same phrases.

Evidence: .sdlc/work/273-direction-reaches-running-build/checks.md:16
Class: a check bound to line wrapping
Disposition: fixed
