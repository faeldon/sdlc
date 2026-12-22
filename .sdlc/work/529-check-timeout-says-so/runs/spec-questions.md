
**Resolved**

- **Its own verdict word, or `FAIL` with a second line?** `FAIL` with a `Timed out:` line. Both readers match only `PASS` and `FAIL`, so a new word would read as no verdict and stall the train.
- **Leave the change out, or stop for the person?** The loop already pauses before leaving out any change with failing checks. The spec keeps that pause and puts a rerun first in the way on. A rerun that passes lands the change with no ejection.
- **Does a hand-run ship need to say anything new?** Yes, briefly: Step 1 names a timeout as one and gives the two ways on (R18).
- **Does `TEMPLATE_READS` need an entry?** The intent expected one. It doesn't: the line is optional, and an entry would report every host's own template as breaking.

**For you to decide**

1. **Is 30 minutes the right ceiling?** I set 1800 seconds, the limit the gate and a deploy already have. A higher one allows slower warehouse builds, but one check could then hold a train and its machine slots that much longer. The ceiling is per check, so a change with several slow checks can still take longer in total.
2. **Should the board say "timed out" too?** The intent doesn't list it, so I left it out. A card will still read `acceptance: 2, failed`, though the train's stop reason on it will name the timeout. Adding it is a small change to `board.py` and `board.html`.

**Worth knowing**

- **An addition the intent doesn't name (R14).** The factory cuts off any `sdlc.py` call after an hour, so raised limits could have lost a whole run with no record. The spec raises that limit to fit the checks.
- **One Outcome is tested differently from its wording.** It asks for a test of a check running past 300 seconds. The suite uses short sleeps and checks the limit passed, and the real 310-second run is listed as yours.
- **Nits and design notes.** None were offered or named, so none were taken in.
