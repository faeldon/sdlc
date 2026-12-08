DECISION: READY

**Why:** All three outcomes in the intent are built and tested. Round 1's code, docs and behaviour reviews are all `VERDICT: PASS`, and the gate record shows `./check.sh` passing. The behaviour check reproduced the refused citation on `main`, saw it accepted on this build, and saw the new tampered-note test fail with the condition loosened.

**Open items**
- None are blocking and no reviewer asked for a change. The code reviewer raised two nits, both filed `minor` in `findings.md`:
  - The `_through_links()` and `_placeholders()` docstrings still say a path that resolves elsewhere is left alone.
  - No test covers a link that points straight into a subfolder of the checkout.

**Decisions to confirm**
- None. The change has no `decisions.md`.

**For the person at ship**
- Look first at `mark()` inside `_through_links()`, in `plugins/factory/scripts/factory.py` and its copy in `scripts/factory_records.py`. It takes the shortest leading part that reaches the checkout or a place under it, and passes over any part followed by `..`.
- The "or a place under it" match is a little wider than the intent's Approach. `plan.md` explains it: it keeps today's result for a link into a subfolder.
- `read_park()`, in `plugins/factory/scripts/parking.py` and core's copy, now drops control characters from `NOTE` lines.
- The reviews and the intent show no change to a published interface.

**Release impact**
- IMPACT: patch — a correct citation through a symlinked checkout path is no longer refused, and park notes are read without control characters. Nobody has to do anything differently.

**Undone items**
- None. The change has no `notes.md`.
