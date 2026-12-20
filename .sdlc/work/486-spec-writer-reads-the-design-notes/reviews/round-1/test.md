VERDICT: PASS

No requirement lacks a test that would fail without it. R1–R12 each have a suite test, and R13–R16 are covered by acceptance checks. I found no test that can't fail.

## Notes

- **R1:** `test_discard_removes_a_seeds_notes` compares the folder tree before and after `--discard`. It would fail if the notes survived or if anything else changed.
- **R2:** the `spec-notes` golden case and `prompt_refusal("spec") is None` are in the R3 test. The `test_prompts.py` run passed with 103 tests.
- **R3:** `test_a_seed_spec_run_reads_the_notes` checks the exact prompt string for four runs: no notes (equal to today's parts), first draft, `--revise` and `--recheck`. It would fail if the part were missing, present on a recheck, or changed the no-notes prompt.
- **R4 and R5:** `test_a_change_spec_run_reads_the_notes` covers no notes, first draft, upgraded, revise and recheck. It asserts `out["notes"]` in each case.
- **R6:** two refusal tests, one for a seed and one for a change. Both assert no session call and no `runs/` record. The change test also asserts that `.sdlc/reports/.gitignore` exists afterwards and that the run proceeds once the notes are ignored again.
- **R7:** `test_start_gives_a_change_the_notes_path`, parametrized over `spec` and `build`. It checks the absolute path and the `exists` and `lines` fields. It checks that `.gitignore` is the only file written. It checks that `git status` is unchanged after a notes file is written. It checks that a refused start writes nothing.
- **R8:** both the preview ordering and `start`'s JSON are tested, including that the preview and question match today's when there are no notes.
- **R9:** the added, edited and removed cases assert the exact refusal text and that no `new` ran. A separate test confirms an old `shown` with no `notes` key still opens.
- **R10:** the test stops `open-seed` after the move, then reruns it. It asserts the notes are in the worktree, that `git status` doesn't list them, and that no file in the change's folder holds their text.
- **R11:** a real `git worktree remove` is run twice. The notes file in the ignored `.sdlc/reports/` directory is removed cleanly. A loose, untracked file is refused, so the test can fail.
- **R12:** an AST and regex test. It asserts that the file list is non-empty and includes `landing.py`, `autopilot.py` and `board.py`, so it isn't a glob that matches nothing.
- **R13–R16:** `checks.md` has four sections. Each joins and squeezes whitespace before grepping, uses short fixed phrases, and leaves the tree unchanged. The R15 check also pins `tools: Read, Grep, Glob`. R16's AST check confirms the four named docstrings contain "notes". I did not run them: `accept` does at landing. I expect each to exit 0 against this tree.
- **Gate:** `build/round-1.gate.md` is `GATE: PASS` for `./check.sh --round`, `Exit: 0`, `Tree: unchanged`, and ends "✔ Validation passed".
- **Commands I ran:**
  - `SDLC_CPUS=2 uv run --group dev pytest tests/test_factory_seed.py -q -k "notes or shown" -n 2` gave 22 passed.
  - `uv run --group dev pytest tests/test_prompts.py -q` gave 103 passed.

- NIT: tests/test_factory_seed.py:2160: the R9 refusal test checks only the `refusals` text and that no `opened` file exists. It would not catch a `new` that ran and was then undone, but `_git_state` equality covers most of that {tests S low}
