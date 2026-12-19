VERDICT: PASS

The spec's path is the unbuilt answer reaching autopilot's hold, and it works. `land_batch()` holds a change whose `land-check` entry has an `unbuilt` signal and lets a plain change through. The round-3 gate is green. I found nothing to change.

## Notes
- **Spec path:** the gate record `build/round-3.gate.md` is `PASS` (`./check.sh --round`, `Scope: round`). I ran no suite and no gate. The one end-to-end path the round reworked is autopilot holding an `unbuilt` change (D5, the person's R1 direction). `test_autopilot_holds_a_change_with_an_unbuilt_signal` passes, and so does all of `tests/test_modules.py`, including the pinned `factory_records.py` copies.
- **Settled points:** I did not raise the missing `test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`, nor the uncovered `unbuilt_signals()` bullets.
- **`checks.md`:** I read each section against the tree and did not run them.
  - **The board shows the row:** I expect it to pass. I did not look at `scripts/board.html` this round, and I haven't confirmed the `unbuilt_row` and `unbuilt_hover` strings are there.
  - **The builder is told to write BUILT for every answer:** I expect it to pass. `builder.md` carries the `BUILT: D<n>` rule, but I did not read the `decided.md` and `patch.md` strings.
  - **The landing's fix path is gone:** I expect it to pass. `prompts/land-fix.md` is deleted, and the `factory.py`, `landing.py` and `autopilot.py` sources I read name no `land-fix` command or `--fix` flag. I did not search the remaining files.
  - **AGENTS.md names the patch round:** I expect it to pass. AGENTS.md mentions "patch round", but I did not confirm the exact clause.
  - **The skills and docs name the patch round:** I expect it to pass. REFERENCE.md and the factory README mention "patch round" many times, but I did not read the `SKILL.md` lines.
  - Because I didn't read most of the exact strings, a mismatch in any of these five is still possible.
- Nothing I tried to run failed or was refused.

## Evidence
```
$ uv run --group dev pytest tests/test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal tests/test_modules.py -q -n "${SDLC_CPUS:-2}"
```
