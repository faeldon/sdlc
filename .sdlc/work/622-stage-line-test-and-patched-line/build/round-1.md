I fixed both bugs. Every command is now rerun on its own and unpiped. The last full gate (`factory.py check 622`) passed on the remote mirror (run 52052488683), and the plugin validation after it passed too. Nothing is committed, and only three files changed: `landing.py`, `test_land.py` and `test_machine.py`.

## Slices

**1. A landed commit no longer blames the person for a round the gate opened (2026-12-27-10).** In `plugins/factory/scripts/landing.py`, `_patched_line()` used to write `the person's words` whenever a round had no answers, kept lines or directions. Now it names the round's cause instead:
- A round the landing gate opened reads `the landing gate (<GATE: file> attempt <n>)`.
- A round with some other cause reads `the landing's <cause>`.
- A round with no cause recorded reads `no recorded cause`.

A round with answers, kept lines or directions reads exactly as before. The docstring says so.

The new test, `tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person`, writes two ask records:
- **A gate round with nothing else in it:** the paragraph must be exactly `Patched (patch-1): the landing gate (622-reopen-drafts/build/land-1.gate.md attempt 2)`, with no `person` in it.
- **A round with a direction:** the paragraph must still read `Patched (patch-2): R1: say more`.

Before the fix the test failed for the expected reason, with the paragraph reading `the person's words`. That red run is the earlier exit 1 the script found.

**2. The stage-line test can no longer race (2026-12-27-9).** In `tests/test_machine.py::test_every_captured_run_leaves_one_stage_line`, the stopped call is now `set -e; true | false` instead of `echo a | false`. `true` writes nothing, so it can't die of a broken pipe (exit 141) when `false` exits first. The expected first line (`<key>` or `<key> 0 1`) and the check of 611 R5 are unchanged.
- **Why not accept 141 instead:** this keeps the expected line exact.
- **The other `echo a | false` cases:** two remain in `STAGED_ALIKE`. They don't race the same way, because they compare two runs' exit codes, which come from the last stage.

## Prove it can fail
- **Approach, a gate round's paragraph:** I flipped `ask.get("cause") == "gate"` to `!=`, and the new test failed on its assertion (`Patched (patch-1): the landing's gate`). Restored, green.
- **Approach, a round with the person's words keeps them:** I made directions add only the bare id, and the new test failed on its assertion (`Patched (patch-2): R1`). Restored, green.
- **Approach, the stage-line test still catches a missing or doubled line:** I made the capture's `printf` in `factory.staged_script()` write its line twice. `test_every_captured_run_leaves_one_stage_line` failed on its `rest == [...]` assertion. Restored, green, and `factory.py` has no diff.

## Tests run
- The new landing test: 1 passed.
- `test_every_captured_run_leaves_one_stage_line` (bash and zsh), the new landing test and `tests/test_modules.py`: 207 passed.
- The stage-line test five times in a row: 2 passed each time.
- `ruff check` and `ruff format --check` on the three files: clean.

## The lists your docs restate
The change adds no count or list. Searching for the `Patched (patch-` paragraph and the old fallback phrase found only `plugins/factory/README.md:349` and `plugins/factory/skills/land/SKILL.md:282`. Neither repeats the fallback, so neither changed.

I wrote no `plan.md`, left nothing in `notes.md`, and have no decisions to raise.

- UNTESTABLE: none

The gate's remote mirror has used up its GitHub Actions budget. Remote gates run on this machine until 2027-01-01 unless the budget is raised, which it puts at $183.

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person
$ uv run --group dev pytest -q "tests/test_machine.py::test_every_captured_run_leaves_one_stage_line" tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_machine.py
$ uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_machine.py
$ git grep -n "the person's words\"\|Patched (patch-" -- docs README.md plugins/factory/README.md plugins/factory/skills
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 622
```
