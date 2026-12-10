DECISION: READY

**Why:** All three round 2 reviews pass, the four changes kept from round 1 are made, and the round's gate record is green (`./round-check.sh`, round scope). The behaviour reviewer recounted the escape figures from history, including the rewritten answer 3, and the intent's outcomes are met: the reading is in `notes.md`, four bullets are in `.sdlc/REVIEW.md`, and no code, skill or agent changed.

**Open items**
- No CHANGE is unresolved.
- Minor, from code review round 2 (F8): `notes.md:140` says "under 10 escapes a row", but the unrecorded row has 13 in the any-exposure column. The conclusion still holds.

**Decisions to confirm**
- None. The change has no `decisions.md` and no open default.

**For the person at ship**
- Read the four new bullets in `.sdlc/REVIEW.md` first, under *The ways this repo's code fails*. Every later review here will follow them.
- Don't take the change's summary from `build/round-1.md`. It says most of the 0.39 rate comes from how it is counted, and that escapes don't cluster by version. Round 1 review showed the data doesn't support this, and `notes.md` now says the version question is open.
- The reviewers did not re-judge every "named / nearby / none" call in the escape table, or which recurring kind each bug belongs to.
- The last two recommendations pull against each other. One proposes a new question rule on escape grounds, and the other says to weigh the next retrospective's figures before changing any question rule on those grounds. Take them together when you pick up either seed.
- No published interface is touched.

**Release impact**
- IMPACT: none — only this repo's own review doc and the change folder differ, so nothing a host receives or runs behaves differently.

**Undone items**
- UNDONE: Retro: report the escape rate by the window the introducing change closed in, beside the window the bug was reported in, and how many escapes came from changes older than the window. The 0.39 counted 13 escapes from changes closed before it, and read as a fourfold rise. → seed: Retro shows escapes by the window the introducing change closed in
- UNDONE: Retro: give the escape rate by plugin version over an equal horizon past each change's close, shown only once every version's row has had it, so a version's rate is never its changes' first days against another's weeks (answer 3 could not set age aside). → seed: Retro compares versions' escape rates over an equal horizon
- UNDONE: Retro: count a finding "on an escape's paths" only when it names the bug or its rule, not when it shares a file; 216's 7 and 244's 5 such findings named 1 of their 6 escapes. → seed: Retro counts a finding against an escape only when it names it
- UNDONE: Approver or arbiter rule: a nit that says the run would stop on it (a mend that can't fix the reply) is not `minor`. Carry it as a seed at least. 2026-12-04-40 was named twice that way. → seed: A nit that predicts a stopped run is never answered minor
- UNDONE: Reviewer prompt (code, test): a change that adds or narrows a reader of agent-written text (evidence, a decision's lines, a draft's split) needs tests built from real replies, several shapes each, and every refusal it adds says how to fix the reply in one mend. → seed: Code and test reviewers ask for real-reply tests of agent-text readers
- UNDONE: Question rule: a builder default that declines to tell agents of a new refusal they must satisfy (249's D2) is asked before the build goes on, not left to the landing's yes. → seed: Ask before building on a default that leaves agents untold of a refusal
- UNDONE: Questions: this reading gives no case for restoring questions as such (the changes that escaped were asked more); weigh the next retrospective's figures against it before any question rule changes on escape grounds. → seed: Weigh the next retro's question figures before changing question rules
