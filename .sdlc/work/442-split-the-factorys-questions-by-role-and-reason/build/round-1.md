I've built all six slices of 442 and left them uncommitted. All the tests I ran pass: 1511 in the nine files the change touches, plus 379 in the doc, agent and feature-map tests. Ruff format and lint are clean, and the `checks.md` acceptance check passes. I didn't run the whole suite; the gate does that.

**What the change does now**
- An agent can give a reason inside the brackets, like `[blocking: spec]` or `[default: scope] (supersedes D2)`. A word from `spec`, `policy`, `scope` or `version` is filed as itself. Any other word is filed as `other`, and an empty reason files nothing.
- `decisions` files the reason as `  - REASON: <word>`, the last line under the new ledger line. A reply with no reason produces exactly the same ledger as before.
- No reader of the ledger matches the reason line, and every write keeps it under its own line. That covers `answer`, the supersede and settle marks, and ship's `--confirmed`.
- In core, `autonomy_counts()` returns `asked_roles`, `asked_rounds` and `asked_reasons`, counted over exactly the questions `asked` already counts. A look counts under reason `look`, and a line with no reason under `unknown`.
- The retro's `autonomy.asked` gains `questions`, `by_role`, `by_round` and `by_reason`. The report's Autonomy section adds a "Questions by role …" line after "Questions answered", left out when there are no questions or for an older report.
- The nit (R13): both copies of `read_instructions()` now refuse a `line` row whose fields have the wrong types.
- The builder and all seven reviewer prompts teach the reason form, and the factory README, `factory.py`'s docstring and `docs/REFERENCE.md` describe it.

**Tests added**
- **R1–R6** (`test_factory_decisions.py`): every reason shape, including before `(supersedes D1)`; a reasonless reply's exact bytes; the reason filed last; filed once, with options filling in above it; every ledger reader unchanged by reason lines; ticks keeping the reason under its line; and identical decisions, verdicts and landing signals with and without reasons.
- **R7, R8** (`test_retro.py`): the split over a ledger of several roles, rounds and reasons, with open, autopilot, settled, superseded, confirmed and finding lines left out; old ledgers count as before, under `unknown`.
- **R9, R10** (`test_retro.py`): the retro's JSON and the report line. I also updated the existing exact `asked` assertion in `test_retro_autonomy_counts_auto_landed_from_the_change_commit` for the new keys.
- **R11, R13**: the two new names are added to `RECORD_NAMES`, and `test_a_row_of_the_wrong_types_is_a_problem` plus the new `INSTRUCTION_TEXTS` rows pin both copies of the type check.

**Tests not seen failing first**
- The slice 1 tests failed for the expected reasons, and R13 failed as expected.
- The R5 reader tests passed as soon as I wrote them, which was expected: they check that readers I didn't change ignore the new line.
- I never saw the R7–R10 tests fail. The shell couldn't get a machine slot for several tries, so I wrote that code before running them. They ran green afterwards, and each one depends on the new keys.

**Other changes**
- `run_state._reanswered()` now accepts the extra reason field that `raised_decisions()` returns.
- `plan.md` is written and still matches what was built. Nothing is left in `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff format --check scripts plugins tests && uv run --group dev ruff check scripts plugins tests
$ sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/442-split-the-factorys-questions-by-role-and-reason/checks.md)"
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_factory_decisions.py tests/test_retro.py tests/test_modules.py tests/test_supervisor.py tests/test_skills.py tests/test_ship_ledger.py tests/test_autopilot.py tests/test_evidence_record.py tests/test_decision_alternatives.py
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_factory_docs.py tests/test_factory_agent.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py tests/test_playbook.py
```
