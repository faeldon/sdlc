
**Open questions resolved**
- *When should a recorded write be sent again?* When the issue, read directly, doesn't show it, as the intent recommends. Note that 2026-12-30-60 suggested a time window instead; where the two disagree the intent wins, and the window is under Alternatives rejected.
- *Does the tracker need a new call?* No. `issue()` (`scripts/trackers/github.py`) already returns comments with their association, labels, state, title and body. In the fake, `issue view` reads the live state while `issue list` lags (`tests/fake_gh.py`), which is the premise of R4.
- *Do notes need the "any earlier post" match from 621?* No. Checking the newest member comment passes all four 610 and 621 tests and fixes 2026-12-30-48, so `_notes_posted()` goes.

**Left for you**
- **Extending the check to `sending` records.** The intent says to check `done` ones. I extended it because the same check is what lets a stopped move under a lagging listing end on one issue. The cost is one direct read, and only after a stop. The alternative is to keep `sending` as today and drop R4's tightening.
- **An issue that can't be read again** (deleted or transferred) fails every rerun of the write that needs it (R13: never guess). If you'd rather have a way out, it would be a refusal that names the issue and suggests retiring the entry. That would be a follow-up.
- **The one duplicate left.** Opening an issue whose answer was lost while the listing lags can still open a second one, as it does today. The record has no number to read, and fixing that would mean searching by title or marker, which this change doesn't do.
- **A renamed nit's theme summary** keeps the old id until that holder's next write. I left it out because the intent doesn't ask for it.

**Nits:** none were offered on these paths, and none taken in, so the Requirements have no `Nits taken in:` line. There were no design notes to read.
