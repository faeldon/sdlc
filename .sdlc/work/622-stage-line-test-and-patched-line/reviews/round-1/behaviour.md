VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The spec names no end-to-end command. I ran the closest path, the change's own tests. The gate record `build/round-1.gate.md` is PASS and I didn't rerun the gate.

## Evidence
- `git diff` against the merge base touches `landing.py`, `tests/test_land.py` and `tests/test_machine.py`.
- **Machine test:** the stopped call is now `set -e; true | false`. The first stage writes nothing, so it can't die of a broken pipe (exit 141). The test's assertions are unchanged, so it still checks one stage line per captured call.
- **Patch line:**
  - `_patched_line()` now reads `ask["cause"]` when `said` is empty.
  - A `gate` cause gives `the landing gate (<file> attempt N)`.
  - Any other cause gives `the landing's <cause>`.
  - A missing cause gives `no recorded cause`.
  - `the person's words` is gone.
  - `read_patch_ask()` already returns `cause` and `gate` as `{file, attempt}`, so the code reads real fields.
- **New test:** `test_a_gate_rounds_paragraph_names_the_gate_not_the_person` builds a gate ask record and checks the paragraph names the gate and holds no "person". It also checks that a round with a direction keeps the person's words (`Patched (patch-2): R1: say more`).
- **Run:** I ran that test and `test_every_captured_run_leaves_one_stage_line` (it has parametrized cases). All 3 passed in 1.48s.
