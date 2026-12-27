
**Resolved:**
- **Where the cases run after the yes:** in Step 3, before `train --begin`, on the tree as built.
  That way `--begin` can leave a change out before its branch moves, and the run sees what today's
  run sees. If the skill runs them late, R7 still covers it. Overturn this if you'd rather they ran
  on the tree that lands: the cost is that a failing far-behind change gets brought up before it is
  left out, and the rule then catches it only at the commit step.
- **Who leaves out a change whose cases failed unseen:** the script, at `--begin` (as the intent's
  *Adds or removes* says) and again in `_land_readiness()`. It records the change like any other
  left-out change, cause `refusal`, its way on `/sdlc-factory:land <NNN>`.
- **Can a clear landing (`clear` true) have cases in scope?** No, from the code: `land_signals()`
  adds the `cases` signal whenever `_cases_due()` holds, whatever the note says (`landing.py`,
  around line 1759), and `clear` means no change has a signal. R9 pins it for cases not yet noted.

**Left for you:**
- **The policy edit.** R10 removes the factory's `cases` from AGENTS.md's *Writes before a WAIT*
  (eleven becomes ten). It narrows an exception, but it is your policy text.
- **Autopilot has the same double run, and is not fixed here.** It runs `accept` before
  `train --begin --by autopilot` (`autopilot.py`, around line 1530), so a far-behind change there
  may also stop at `commit`. The intent's constraint keeps autopilot's landing unchanged, so this
  spec leaves it alone. Worth a seed if you want it fixed.

**Design notes accounted for:**
- **The yes approves the paid run, with no question of its own:** R1, R2, R8.
- **A case that fails after the yes leaves that change out, and the rest lands:** R6, R7. The notes
  recommended this, and the intent's Outcome adopts it.
- **The notes' fix for the double `accept`:** R2, R3, R4. One change from the notes: `--begin`
  names the changes to check itself, rather than the skill working them out from `brought_up` and
  `passed`.
- **The options the notes turned down** are all under *Alternatives rejected*.
- **Not taken: the `idea` case's `asks-the-question` grader.** Its regex accepts neither the grill
  offer nor the notes form of the filing question. Fixing it is `evals/` content the intent doesn't
  name, and checking a fix takes a paid run. But after this change a landing with that case in
  scope will leave its change out until the grader is fixed, so it is worth filing as a bug first.
- **The notes and the intent don't disagree.**

**Nits:** none were offered in the prompt or named in the intent, so none are taken in.
