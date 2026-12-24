
**Resolved**

- **Which parts of `orienting.md` does the supervisor still need?** Six one-line facts that no script prints:
  - the background tasks it started
  - an open design conversation
  - how ranked instructions order the picks
  - when and where an outside reading was made
  - `!` on a command only you can run
  - version and setup notes said once a session

  The ten picks, *Noise to filter* as a section and *Claude Code's own features* go. `/sdlc:status` already holds an order of picks and the landing advice.
- **Do `park.md` and `rerun.md` fold together?** No. A run that needs one would then read both, to save a heading.
- **Should `start` or `verdicts` print a new field?** No. `start` already words the question, details and preview, and `verdicts` already names the step.
- **Is a skills' case run before and after?** There is none to run. The intent says cases in `evals/` drive the build skill, but none does: `tests/test_evals.py` pins that a change to it calls for no case. The evidence is the existing tests, the two new guard and command tests, and your one try in Verification.
- **Has 550 landed?** Its change is already in this worktree's base: `tests/test_skills.py` cites it.

**Left for you**

- **Is it fine to lose *One change or several*?** It says when to split work before filing a seed, and it is written nowhere else. I cut it as steering. Keeping it as one line would fit the budget, but R9 and R10 would need to change.
- **Are new tests in the suite acceptable?** The intent says the tests pass unchanged in what they assert. I add three and lower one ceiling, and loosen nothing. The alternative is one-time checks, which wouldn't protect the guards from the next cut.

**Worth knowing**

- **The one-third cut is tight.** Step 2 and the frontmatter stay whole, so the rest shrinks by about 40%. If that can't be done without losing a guard, the builder stops and asks you.
- **The base sizes come from the intent and the register.** I couldn't measure them here. I set the ceilings low enough to allow for rounding, and the builder records the exact figures.
- **An open seed goes slightly stale.** 2026-12-23-21 (handback prints the landing facts) cites `orienting.md`'s *Landing now or waiting*, which this removes. The same advice is in `/sdlc:status`'s `factory.md`, so the seed still makes sense.
- **Design notes:** every decision in them is taken, as a requirement or under Alternatives rejected. They don't disagree with the intent and name no file I couldn't read.
- **Nits:** none were offered, so none are taken in.
