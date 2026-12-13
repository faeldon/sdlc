- KEPT: code: C1: plugins/factory/scripts/evidence.py:796: a call holding one command and a comment (before it or trailing it), cited as the command alone, still reads as never run, because `_part_run()` skips one-part calls; match such a lone part and test it with exit 0 and exit 1
- KEPT: behaviour: C2: plugins/factory/scripts/evidence.py:796: the same defect for builder and behaviour check (`# probe\npython3 x`, `python3 x # run it`, `python3 x\n# done`); let a lone part that differs from the stripped call match, and add an `evidence_problems()` test for one command under a comment line

## Notes

- **One fix for both:** C1 and C2 describe the same defect at the same line, so a single change and its tests answer both.
- **Confirmed by running it:** I loaded `evidence.py` under `uv run --group dev python -I`. For `# probe\npython3 x`, `python3 x  # probe`, `python3 x\n# done` and `python3 x # run it`, `command_parts()` returns the single part `python3 x`. `_expected_run()` with exit 0, cited as `python3 x`, returns `(None, None, False)` for all four.
- **Why it matters:** the intent's Outcome gives `# probe\npython3 x` as its own example, and its Problem is that such a citation reads as never run.
- **Gate:** `build/round-1.gate.md` records PASS (`./round-check.sh`, `Scope: round`, exit 0). I didn't run the gate or any pytest.
- **Read:** `intent.md` (Tier 1, so there is no `spec.md` or `plan.md`), the diff, `git status`, both reviews and `decisions.md`.
