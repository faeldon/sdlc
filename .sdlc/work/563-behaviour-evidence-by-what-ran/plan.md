# Plan

> Written after reading `evidence.py`'s `_judged()`, `factory.py`'s mend (`_task_prompt()`'s
> behaviour branch, `MEND_MARKERS`, `mend_causes()`), `prompts/mend.md`,
> `agents/reviewer-behaviour.md` and the tests that pin them.

## Files to change

- `plugins/factory/scripts/evidence.py`: `_judged()` gains a branch for `role in RUNS_THE_CHANGE`
  after its three record checks (unrecorded, missing, unvouched, unchanged): it reads the record's
  calls (`read_evidence_record()`, reused), keeps the latest `run`'s, and returns one problem,
  `RAN_NOTHING` ("its session ran no command"), when none of them gave an exit; else no problem.
  As built, the latest run is the record's `## Run` count, so an empty latest run counts, and a
  call with an exit is one that started: the harness's and a hook's refusals have none.
  `cited_commands()` is never called for it, so it yields no never-ran finding either. The
  docstring's opening and *The judgement* say the behaviour role is judged by its record alone;
  `_wrong()`'s `RUNS_THE_CHANGE` branch, now unreachable, goes (its `role` parameter kept, see
  `notes.md`).
- `plugins/factory/scripts/factory.py`: `MEND_MARKERS` maps `evidence.RAN_NOTHING` to
  `no-evidence` (an existing cause: `MEND_CAUSE_NAMES` is unchanged); `evidence_mend()`, which every
  behaviour mend and reask passes through, sends a new `mend` part, `behaviour-evidence`, for a
  reply under `reviews/`, whose words say the script checks only that its session ran a command;
  `PROMPT_PARTS` declares it.
- `plugins/factory/skills/build/SKILL.md`: Step 1's line on what each reply owes.
- `tests/prompts/`: the three recorded behaviour mend prompts, re-recorded.
- `plugins/factory/prompts/mend.md`: the `behaviour-evidence` part.
- `plugins/factory/agents/reviewer-behaviour.md`: the `## Evidence` paragraph asks for prose of
  what was run and what it showed, no `$ ` syntax; the "never as a `$ ` line" sentence by the gate
  record goes with it.
- `plugins/factory/README.md`, `docs/REFERENCE.md`: any line saying a behaviour check's citations
  are matched (searched with `git grep`).
- Tests: `tests/test_evidence_record.py` (new tests; the behaviour-role citation tests move to the
  builder role, or assert the new judgement), `tests/test_factory_agent.py`,
  `tests/test_factory_depth.py`, `tests/test_skills.py` where they pin the old prompt text.
- Fixtures: 560's and 561's round-1 behaviour replies and records, copied into `tests/fixtures/`.

## Work order

1. The judge: tests for a list-item reply, a reply with no `## Evidence`, a record of only refused
   calls, an empty latest run, and the builder's list-item reply still stopping; then the branch in
   `_judged()`, the constant, and the old behaviour-role tests brought in line.
2. The replay: 560's and 561's fixtures judged clean; a one-off replay over history's vouched
   behaviour records, cited in the report.
3. The mend: its words and its cause (`mend_causes()` on the new problem gives `no-evidence`).
4. The prompt and the docs, with their pinning tests.

## Tests

- Outcome 1 (record alone passes): `test_a_behaviour_check_is_judged_by_its_record_alone`.
- Outcome 2 (ran nothing stops): `test_a_behaviour_check_that_ran_nothing_stops`.
- Outcome 3 (builder unchanged): the existing builder tests, unchanged, plus a list-item builder
  reply still stopping in the first test.
- Outcome 4 (prompt and mend words): the prompt tests in `test_evidence_record.py`,
  `test_factory_depth.py`, `test_skills.py`; a mend-words test.
- Outcome 5 (replay): `test_560_and_561_behaviour_checks_pass`, and the history replay in the
  report.

## Rollback

Nothing outside git: `git revert` undoes it all. `runs/never-ran.jsonl` simply gets no behaviour
lines while this stands.
