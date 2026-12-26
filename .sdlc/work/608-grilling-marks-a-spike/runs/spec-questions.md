
Notes on the draft:

**Resolved from the code:**
- **How a line is marked.** A fixed tag at the start of the *Still open* bullet, as the intent recommends (R1, R3). It is pinned to `skills/idea/SKILL.md`'s template by a test (R2), so the core form and the factory reader can't drift apart.
- **Stop at the offer, or go on?** It stops, but by a different route than the intent recommends. The intent's version was "a plain rerun goes on without it". That doesn't work, because `_spike_seed_why()` refuses a spike while a seed folder holds the seed (`factory.py`, the "draft folder holds" refusal). So `seed` writes nothing at the offer, and the way on is `go on` in the same session or `--without-spike` (R5, R6, R9). **Please confirm this, because it departs from the intent's recommendation.**
- **Which spike answers count.** Any `## From a spike` heading after the mark, within the same seed's notes (before the next level-one heading). Position stands in for date because `_spike_append()` only appends, and lines carry no filing date.
- **Design notes, each decision accounted for:**
  - Grilling finds the question and the spike runs when the seed is picked for building: R1, R5, R9.
  - The mark is only a line in the notes: R1.
  - The build offers the spike before the spec-writer starts: R5, R9.
  - The findings are named in the build question: R8.
  - The feasibility exception: R10, with the disagreement below.
  - Waiting on 2026-12-26-10: met, since it landed as 584, so `depends_on:` stays empty.
- **Nits.** The prompt offered none and the group holds none, so the Requirements have no `Nits taken in:` line.

**Left for the person:**
- **Feasibility: a disagreement between the notes and the code.** The notes say a feasibility question "runs as a spike during the idea phase, before the seed is filed". But `/sdlc-factory:spike` needs an open register id and appends to the filed notes, so it can't run before filing. R10 follows the intent's own wording: the grilling says so, nothing is filed, the person tries it in a session of their own, then files. Two other options:
  - File the seed marked, spike it, and retire it if the answer is no. This uses the spike as it is, but files something that may never be built.
  - Extend the spike to take an unfiled idea. That is a change of its own.
- **The script reading the notes.** The design notes say nothing about this. It is a policy change to 486's "never reading what they say" (see *Contracts touched*). The intent asks for it, but this is the person's call.
- **Naming unanswered marks in the build question.** R8 adds a `⚠ ` line for an unanswered mark, as well as one for findings. The intent asks only that `start`'s JSON say both facts. The line serves O6 ("a guess the person never saw flagged"). Drop it if that is more than you wanted.
- **Autopilot.** Autopilot will build a marked seed without a spike and without flagging it. Holding such a seed would need autopilot to read the notes, which its contract forbids. Say if you want that as a seed of its own.
- **The change path.** A change already opened (`start <NNN>`, its notes in the worktree) gets no offer and no flag, since a spike on an open change is `stage: spike`, set by hand. That is out of scope here.

**Unread:** none. The notes name no image or file that I couldn't read.
