All three slices are built, and the full gate passes (6860 passed, 76 skipped). Two of the intent's premises turned out not to hold, so some of the work is preventive rather than a fix; both are raised below.

## Slices

**1. The `not in prompt` sweep.** A builder's prompt (and the resolver's and a landing fix's) carries the worktree path only through `check_line()`. Slugs are lowercase letters, digits and hyphens only (`slugify()`). So a guard is exposed only if it is made of those characters alone. I went through every negative assertion on an agent prompt:
- **Safe already:** phrases with a space (`two things`, `name it`, `a long line`, `kept again`, `Nits handed`, `only new work`), guards with a capital letter (`R2`, `D3`, `Reconsider`), and guards with `:`, `/` or `.` (`Reworked:`, `src/b.py:2`, `tests/t.py:3`, `build/land-{n}.md`).
- **Exposed:** the four register ids `NAMED_NIT`, `ELSEWHERE_NIT`, `OFFERED_NIT` and `N_FILE`. They are on spec prompts, which carry no path today, so none was red.
- **Changed:** the four tests in `test_factory_decisions.py` and `test_factory_seed.py` now check `unpathed(prompt)` and run under `slug_holding()` of their ids.
- **Left as is:** `moved` in `test_land.py`, a 40-hex commit id on a land-review prompt with no path (in `notes.md`).
- **New helpers** in `tests/factory_helpers.py`: `slug_holding()`, which points `FACTORY_SCRIPT` at a worktree whose slug holds the given words, and `unpathed()`, which takes that exact path out of a prompt.

**2. `MACHINE.md`.** Four fixes:
- The strip and the `Machine` line now say `slots by measured fit`.
- The cores message can end `; CPU is stalled)`, and the page now says so.
- Added the "no CPU reading now" line.
- Added the hand gate's `, up to <wait>` suffix.

**3. `run_mode(folder)`** in `scripts/sdlc.py`. `_stalled_changes()`, `cli_status()` and `board.py`'s entry now all call it.

## Tests added
- `tests/test_prompt_paths.py::test_a_slug_never_reaches_a_swept_assertion`: under a slug holding the guarded words, the build prompt holds them through its path, and `unpathed()` removes only that path. It failed first on the missing helper.
- `::test_no_prompt_assertion_guards_a_word_a_slug_can_hold`: scans `tests/` for an exposed guard not read through `unpathed()`. It was red on the four ids, then green after the sweep.
- `::test_the_guard_finds_an_exposed_assertion`: shows the scan itself can fail.
- `tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints`: builds the `Machine` line, the strip, and the slot, agent, place, memory, room and hand-gate lines from the code and finds each in the page. It was red first on the `Machine` line.
- `tests/test_stalled.py::test_status_json_and_the_board_read_mode_as_status_does`: `status`, `status --json` and the board agree with and without `runs/`, and only `run_mode()` still holds the rule. It was red first on the missing `run_mode`.

Named run: 26 passed. Ruff check and format are clean.

## plan.md
Written first. After that it was updated to: four sweeps instead of five (`moved` left), and the proving tests in a new file `tests/test_prompt_paths.py`, because `test_prompts.py` loads its own copy of the script under test.

## notes.md
Two open items: the scan reads only prompts named `prompt`, `prompts` or `told`; and `test_land.py`'s own copy of `factory.py` is out of `slug_holding()`'s reach.

- FINDING: The sweep's premise is narrower than the intent says. A slug can't hold a space, a capital letter, `:`, `/` or `.`, so almost all of the 18 assertions, `two things` and `name it` included, were already safe. Only four register-id guards could clash, and their prompts carry no path, so no gate was ever at risk from them. The new scan stops a future exposed guard from landing.
- FINDING: Nit 2026-12-18-10's premise doesn't hold. The non-JSON path already set `mode` with the same `runs/` rule (its literal wins the dict merge), and so does the board, so the three never disagreed. `run_mode()` removes three copies of the rule; it does not fix a disagreement.
- DECISION: [default: spec] Test `run_mode()` with a change whose `runs/` folder is removed, rather than "a `runs/` folder that isn't read as a factory change"? Going ahead with the removed folder unless told otherwise.
  - OPTION: a change without `runs/` — under the one rule, this is the only other mode that exists, and the test checks all three readers agree in both states
  - OPTION: add a second signal to the rule (e.g. stage or records) so a `runs/` folder can be non-factory — this would invent behaviour the spec doesn't ask for and would change what `status` shows
  - WHY: the intent's own constraint that `status`'s output stays as it is today

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_prompt_paths.py tests/test_factory_decisions.py::test_the_spec_prompt_offers_the_nits_on_the_intents_paths tests/test_factory_decisions.py::test_an_autopilot_spec_prompt_offers_no_nits tests/test_factory_seed.py::test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_stalled.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 443
```
