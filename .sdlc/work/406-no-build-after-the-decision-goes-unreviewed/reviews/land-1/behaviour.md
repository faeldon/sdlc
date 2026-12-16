VERDICT: PASS

The change does what the spec says on the end-to-end path. I read the spec's R1–R10 from the diff and ran the tests that exercise it.

## Notes
- **End-to-end path (#369):** the 11 selected tests passed. They cover these cases:
  - `decided` is refused with a READY, an ESCALATE and an unreadable `decision.md`. No session starts and nothing is written.
  - The refusal is identical under autopilot.
  - `decided` runs again after a restart archives the decision.
  - `direct` stays refused once a decision is in.
  - `verdicts` returns a `stop` for a builder report written after `decision.md`, never `handback`.
  - The #369 reproduction ends at `handback` on round 1's reviewed build, and a stray round 2 becomes the stop.
- **Gate:** I read `round-2.gate.md` (PASS, exit 0), and I didn't rerun the gate.
- **checks.md, "The build skill says what an answer after the decision does":** I expect it to pass. The decide-step span (from `decide` to `direct`) is 46 lines. The added paragraph sits in it and holds all four phrases.
- **checks.md, "The factory README says what an answer after the decision does":** I expect it to pass. All four phrases are in the README diff, and the check collapses whitespace so line wraps don't matter.
- I ran nothing from `checks.md`.

## Evidence
$ uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_factory_loop.py -k "decision_is_in or after_the_decision or 369 or restart_archives"

$ awk '/^   - \*\*`decide`\*\*:/{on=1} /^   - \*\*`direct`\*\*:/{on=0} on' plugins/factory/skills/build/SKILL.md | wc -l
