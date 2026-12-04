VERDICT: PASS

I found no Critical or Required findings. I read the diff and the gate record but ran no tests myself.

## Notes
- Requirement coverage:
  - R1–R3, R5 and R10: `loop_state()` keeps `exhausted` false and takes the `rework` branch while the docs round is due. A kept change in the docs round still exhausts, because the existing `>= run["rounds"]` count holds there.
  - R4 and R12: both rest on the gate `docs_round()` makes on `[light] rounds < rounds`.
  - R6–R7: `_rounds_at_depth()` reads the depth with the docs round excused, then reads it again without the excuse when the round strays or has no snapshot. This keeps the depth script-decided and the run unable to lighten.
  - R9: the `docs` prompt part is declared in `PROMPT_PARTS`. The docs round hands no nits.
  - R11: `build_question()`, `build_preview()` and the skill template all name the docs round, and only where it can happen.
  - R13: the README bullet is updated.
- Tests: the new tests and golden prompt case are in the diff, as the spec names them. `build/round-1.gate.md` shows `GATE: PASS` overall, though its first attempt failed.
- Done well: `docs_round()` reads only paths, snapshots and the arbiter's file, so no agent's judgement decides what counts as a doc. `_judge_rounds()` is a clean extraction, so the depth can be re-read without duplicating the reviewer and `complete` logic.
- NIT: plugins/factory/scripts/factory.py:1893: `_rounds_at_depth()` calls `_sensitive(root, base)` twice in `cmd_start()`'s path, once for the question and once for the preview, and again inside `_rounds_at_depth()`. Binding it once in `cmd_start()` would tidy this. {refactor S low}
