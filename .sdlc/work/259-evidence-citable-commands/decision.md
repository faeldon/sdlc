DECISION: ESCALATE

**Why**
- The build matches the intent. Both briefs gained the sentence about running each cited command on its own or joined with `&&`, never `;`. The chained-part refusal now says "run it on its own, or join it with `&&`". Two tests pin the wording.
- All three round-1 reviews are PASS with nothing open, and the gate is green.
- The only thing holding it back is D1, which is a scope default. I may not settle or confirm one of those, so the person decides it.

**Open items**
- None. No reviewer raised a CHANGE.

**Decisions to confirm**
- ESCALATED: D1: whether the behaviour reviewer's brief belongs in 259 is a question of scope, which only the person decides. The build assumed it stays out, as the intent's Outcome names only the builder and resolver briefs. The intent's own open question left this undecided.
  - OPTION: file separately (the default) — 259 stays the narrow `;` fix. The behaviour reviewer's failure is a different one: it cited a file it read with Read, not a chained command.
  - OPTION: take it in here as a third brief — one change instead of two, but its sentence and test would be about something else, which goes beyond the Outcome.
  - WHY: the Outcome names only the builder and resolver briefs, and the behaviour reviewer's failure is a different one.

**For the person at ship**
- Look first at the chained-part refusal's new wording in `evidence_problems()` (`plugins/factory/scripts/factory.py`) and the one sentence added to `## Evidence` in `plugins/factory/agents/builder.md` and `resolver.md`.
- The change touches no published interface.

- IMPACT: patch — builders and resolvers get clearer guidance and a clearer refusal message, and no rule of what passes changed.

**Undone items**
- UNDONE: The behaviour reviewer cited a `cat` of the gate record it never ran (read with Read instead) on 253–256: its brief could say to cite only a command it ran in a shell, never a file it read with Read. Left out of 259 (D: default); file as its own bug. → seed: Behaviour reviewer cites only commands it ran in a shell, never a file it read with Read
