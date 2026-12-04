VERDICT: PASS

Every requirement R1–R18 has code and a check that would fail without it, and I found nothing Critical or Required. The gate record (`build/round-1.gate.md`) is green. I ran no tests myself, and I judged the new tests by reading them rather than running them.

## Notes
- NIT: plugins/factory/skills/build/SKILL.md:187: the sentence "If one of those four is missing, send it back once, to the same spec-writer, which keeps its draft in context, and" now runs well past the file's wrap width after the added item; rewrap it {style S low}
- NIT: plugins/factory/scripts/factory.py:2013: `requirement_items` and `move_spec` find `## Requirements` and `## Verification` by line match without tracking code fences. A fenced `## ` line inside a section would end it early. That is unlikely in a spec, but a one-line comment saying so would help {robustness S low}
- Done well:
  - `move` is a fixed script edit on the person's ticked answer, so no agent writes the approved spec.
  - Autopilot is refused at three points: `autopilot_answer()`, `build_step()` and `cmd_move()`.
  - `PAUSES` is updated in both copies, and the spec itself is the record of the move, so a rerun finds nothing left to do.
  - Tier 1 and later-round `UNTESTABLE` handling is kept as it was.
  - The guide, `defaults/` and `.sdlc/SDLC.md` follow the slot rules, and `AGENTS.md` was updated to match.
- Ran: read `intent.md`, `spec.md`, `checks.md`, the full diff and the gate record. No tests or commands run.
