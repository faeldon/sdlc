
Resolved from the code:

- **Does `[light] reviewers`, when a host set it, stay the panel or become the floor?** Under this design both answers are the same. The builder can only skip, never add, and the floor is the host's whole list, so nothing is skippable and the host's panel runs as written (R4, R5).
- **Should the builder choose at all?** It does, but only to skip, only above a floor the script holds, and only once per run. The landing's behaviour round, the question, the board and the retrospective all show what it chose. *Alternatives rejected* says why a script rule and a pre-round arbiter lost. This keeps the intent's Outcome. I changed its form: the builder names the reviewers it *leaves out*, each with a reason, not the ones it runs. A missing line is then safe, and the reason sits on the risky call. Say if you want the intent's form instead.
- **Does a round with fewer reviewers need its own line in the retrospective?** Yes. It is R15's `by_panel`, beside `by_approval`. Without it, the intent's measure would have to be worked out by hand.

Left for you:

- **Is `behaviour` part of the floor?** I left it out. 125's miss was a behaviour catch, but the landing runs the behaviour reviewer on every change after its rebase, so a skipped build-round behaviour review moves a catch to the landing rather than shipping it. Behaviour is also the biggest cost (103 runs). In the floor, only `test` at Tier 2 is skippable, and the saving shrinks to a fraction of the 63 test runs.
- **Should a skip be a landing risk signal?** I said no (R12), so autopilot and auto-landing keep working. Yes would mean every lighter change waits for your yes at the landing.
- **Should the approver be told of the skips?** Not in this spec. Telling it would let it escalate a change whose skips look wrong, at the cost of one more prompt part and scope the intent didn't name.
- **Re-asking held approvals.** Because of R13's digest change, every run approved but not yet started when this lands will ask again once. The alternative is a run building under a yes whose terms didn't mention skipping.

Nits: the prompt offered none and the intent names none, so none are taken in and the Requirements section has no `Nits taken in:` line.

Design notes: none were named in the prompt, so none were read.
