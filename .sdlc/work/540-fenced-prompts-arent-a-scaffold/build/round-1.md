A written spec whose only `<…>` lines sit inside a code fence now reads as written, in both `sdlc.py` and the factory's copy of the rule. The prompt called this Tier 2, but `intent.md` says Tier 1, so I built to its Approach. It touches several files, so I wrote a `plan.md` too.

**Slices**
1. **`is_unfilled()` in `scripts/sdlc.py`:** it counts prompt lines outside fences, using the existing `FENCE_RE` the way `open_items()` does. `checks.md` is an exception (D1 below).
2. **`_scaffold()` in `factory.py`:** same reading, still its own copy. The module already had an identical `FENCE_RE`, so I reused it instead of adding a second one as the Approach said.
3. **Docs:** I reworded the `AGENTS.md` sentence in place, and its Architecture section is still 400 lines. `docs/REFERENCE.md` (*Templates*) stated the same rule and wasn't in the intent's file list, so I updated it too.

**Tests and their broken runs**
- **A fenced example reads as written:** `test_is_unfilled_skips_a_fenced_example` was red on the old code. It went red again when I inverted the fence condition.
- **Prompts outside a fence still make a scaffold:** `test_is_unfilled_counts_the_prompts_around_a_fence` went red under the same inversion, and so did the existing untouched-template test.
- **The `checks.md` template still reads as unfilled:** I removed the exception, and `test_is_unfilled_reads_the_checks_template_s_fenced_prompt` and the existing `test_the_template_itself_is_unfilled` went red.
- **The factory's copy matches:** I dropped `not fenced` from `_scaffold()`, and `test_the_scaffold_rule_is_sdlc_s_own` went red. It now pins the fence pattern and compares both functions on fenced texts.

All the code is restored. The six test files I ran pass (1168 tests), including `test_defaults.py`, `test_acceptance.py` and `test_retro.py` unchanged, and lint and format are clean. I didn't run the whole suite. `plan.md` records both departures from the Approach, and there is no `notes.md`.

An unclosed fence hides the rest of the file, as the intent's open question proposed.

- FINDING: The Approach as written would have broken the intent's own constraint. `templates/checks.md` has two prompts, one of them inside its `sh` fence, so skipping fences everywhere would make an untouched copy read as written, and its placeholder would be listed as a check to run.
- DECISION: [default: spec] Keep counting fenced prompts in `checks.md` alone? Going ahead with that exception unless told otherwise.
  - OPTION: except `checks.md` inside `is_unfilled()` — vet, accept, status and the board all agree and the template is unchanged; one file name is special in the rule
  - OPTION: add a second prompt outside the fence in `templates/checks.md` — no special case; a host's own copy of the old template would read as written
  - WHY: the intent requires every template to still read as unfilled, and in `checks.md` the fence is the check itself, not an example

## Evidence

```
$ uv run --group dev pytest -q tests/test_sdlc.py tests/test_factory_agent.py tests/test_acceptance.py tests/test_defaults.py tests/test_retro.py tests/test_output_checks.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ git grep -nE "with .<.|more left in a file" -- docs README.md AGENTS.md
```
