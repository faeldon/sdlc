VERDICT: PASS

I found no Critical or Required findings. I did not run any tests myself. The gate record (`build/round-1.gate.md`) is `GATE: PASS` and shows `./check.sh` exiting 0.

## Notes
- R1/R3: `cmd_agent` works out `mend_causes()` before the session, from the same verdict state the mend prompt uses.
  - A build mend or reask reads `state["problems"]`.
  - A landing mend or reask reads `landing.land_verdict(..., land_round(folder))`, which is what `_land_task()` calls with the same arguments.
  - Both are filtered by the target's path, as `evidence_mend()` does.
  - The cause line is written just before the `runs/mended` line, after the failed-session return.
- The classifier follows the spec's order. The evidence wordings are now constants that `evidence_problems()` formats into its messages, so each wording lives in one place. `READ_NOT_RUN` is matched before `CITED_NEVER_RAN`, which gives R4.
- R2/R10: `runs/mended` is untouched. `MEND_CAUSES` appears in `factory.py` only in its definition and `cmd_agent`'s writer.
- R5/R6/R7: `autonomy_counts()` splits each cause line at its last space and matches it to a mend line by exact text. A mend with no cause line counts as `unknown`, an unrecognised token as `other`, and reask lines are not counted. `_stop_order` puts `unknown` last and breaks ties in `MEND_CAUSE_NAMES` order. The text clause is dropped when there are no mends.
- R8/R9: the `factory_records.py` copies match the factory's, and the behaviour brief now names the gate record in prose only. The "Read tool is no command" sentence is still there.
- R11: `docs/REFERENCE.md` and `docs/RETRO-SCORECARD.md` are both edited. I did not check their wording against the tests, because the docs reviewer reads them.
- NIT: `scripts/retro.py` `_stops_by`: the clause reads "by cause, a mend with two counted under each: …", where the spec's example reads `by cause: …`. The wording is allowed, since R7 requires the line to say so, but it is a little clumsy. {style S low}

I reviewed the diff against the spec's requirements and did not run any commands.
