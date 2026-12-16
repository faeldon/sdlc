I've fixed both KEPT points: the refusal text, the README and the build skill now give the same account. Both acceptance checks pass and the 12 named tests pass. I didn't run the full suite again this round.

The account all three now give:
- After the approver's decision, the supervisor writes no answer into `decisions.md`.
- `/sdlc-factory:decide <NNN>` records and asks that line after handback.
- An ESCALATE goes back to build instead, with `/sdlc-factory:build <NNN>`.
- If an answer was already written, it stays in `decisions.md` unbuilt, because `agent --task decided` refuses once `decision.md` is in.

**KEPT 1 (does the answer stay in `decisions.md`, or is none written):** The rule is "write none", and an answer already written stays unbuilt. Both are true together, because the refusal only fires on a line that is already ticked. R2 also requires the refusal to say the answer stays in `decisions.md`.
- **Refusal text** in `decided_after_decision()`: now says the answer is "already written, stays in decisions.md unbuilt".
- **README:** now says the supervisor writes no answer then, and that `decide` records and asks it.
- **Skill paragraph:** adds that an answer already written stays unbuilt.

**KEPT 2 (when `decide` asks the line):** Both docs and the refusal now say "after handback", with "an ESCALATE goes back to build instead, with `/sdlc-factory:build <NNN>`". That replaces "once the change is handed back" in the README and "once the change is at `stage: test`" in the skill.

`checks.md` now greps for the new wording in both sections: the decide step's span in the skill and the README's *Decisions* sentence. `plan.md` and `notes.md` are unchanged.

- UNTESTABLE: none

## Evidence

$ uv run --quiet --script scripts/sdlc.py accept 406
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_factory_loop.py -k "decision_is_in or after_a_restart or after_the_decision or 369"
$ uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
