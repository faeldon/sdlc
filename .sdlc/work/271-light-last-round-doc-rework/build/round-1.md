I built the docs round: a light run whose last light round keeps only changes to docs now gets one more rework, reviewed by the docs reviewer alone. Everything is left uncommitted. I reran both commands the script rejected, each on its own with no pipe. The 7 affected test files pass (1004 tests), including the 77 prompt tests. Ruff check and format check are clean. The full gate never started: my one try waited 20 minutes without getting a gate slot and was stopped, so the factory's own gate will be the first full-suite run on this build.

## Slices built

1. **The docs round is offered and reviewed light** (R1–R8, R10, R12).
   - In `factory.py`, a new `docs_round()` decides from paths alone whether the round after the last light round is a docs round. It checks that `[light] rounds` is below `rounds`, that the last light round is complete and arbitrated, that every kept change's path is a reviewed doc, and that the round is neither stuck nor untestable. Once that round is built, its changes must be docs alone.
   - `depth()` gets two options: one leaves the docs round out of "beyond `[light]`", the other turns the run full when the docs round's build changed more than docs.
   - `_rounds_at_depth()` first reads the run with the docs round left out. If that round then turns out not to be a docs round, it reads the run again without the exception. The reviewer and `complete` judging moved into a helper, `_judge_rounds()`, so it can run twice.
   - In `run_state.py`, `loop_state()` names `rework` instead of exhausting when the docs round is due. It counts the round in `limit`, expects `["docs"]` at that round's review, hands no nits, and reports a new `docs_round` field.
2. **The builder is told** (R9): a new `## docs` part in `prompts/rework.md` (declared in `PROMPT_PARTS`) names the kept docs as the only paths to edit.
3. **The question names it** (R11): `build_question()`, `build_preview()` (which now takes the sensitive list) and the build skill's template add the docs-round wording, only with a sensitive list and `[light] rounds < rounds`.
4. **Docs** (R13): the README's *Depth follows risk* bullet now covers the docs round.

## Tests added
All in `tests/test_factory_depth.py`, one per requirement, named as in the spec. R2 has four cases (code, doc plus code, test, the change's folder), and R7 has two (a delta that strays, no snapshot).

Two tests passed before any code changed:
- **R12 (max runs):** only arithmetic against the unchanged `max_runs()` formula, as the spec designs it.
- **R11's new omission test:** it pins what the question already did.

Every other new test failed first for the expected reason.

I also updated three existing assertions:
- the gate and light-depth question test and `test_skills.py`'s template, as the spec asks;
- `test_start_build_previews_the_run`, because its `Rounds:` line gains the clause at the defaults;
- `test_the_build_question_carries_on_an_upgraded_run`, because an upgrade starts a new run, which can take a docs round.

In `tests/test_prompts.py` I added a recorded case `rework-docs` (with `tests/prompts/rework-docs.txt`) and a `PROSE` line, since every declared prompt part must be rendered by some case.

## `plan.md`
Written before the code. After the build it also lists the prompt case, the upgraded-question test, and the new helpers `_judge_rounds()`, `_docs_at()`, `_docs_round_can()` and `DOCS_ROUND_CLAUSE`.

## `notes.md`
Nothing added.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_depth.py tests/test_factory_loop.py tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py tests/test_prompts.py tests/test_factory_agent.py -n auto
$ uv run --group dev pytest -q tests/test_prompts.py -n auto
$ uv run --group dev ruff format plugins/factory/scripts/run_state.py && uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q tests/test_factory_depth.py tests/test_factory_loop.py -n auto

The gate failed on one test, now fixed: my new R12 test (`test_a_light_run_with_its_docs_round_stays_within_max_runs`) took a `capsys` fixture it never used. The repo's `test_no_test_takes_a_fixture_it_never_uses` (in `tests/test_suite_shape.py`) rejects that. I removed the argument from the test.

`tests/test_suite_shape.py` and `tests/test_factory_depth.py` now pass together (85 tests), and ruff check and format check are clean on the changed file. I didn't rerun the full suite; the factory's gate runs it on this fix. The rest of the gate's run was already green: 4546 passed and 30 skipped, with this the only failure.

No code changed, so `plan.md` is unchanged, and `notes.md` has nothing new.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_factory_depth.py -n auto && uv run --group dev ruff check tests/test_factory_depth.py && uv run --group dev ruff format --check tests/test_factory_depth.py
