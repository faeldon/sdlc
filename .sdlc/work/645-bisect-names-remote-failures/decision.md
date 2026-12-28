DECISION: READY

**Why:** Each Outcome bullet is built and tested, and all five reviewers returned `VERDICT: PASS` with no CHANGE items. The tests cover a tail shaped like 599's land-1 and the cut, `ERROR`, ruff, `Would reformat:` and no-`FAILED` variants. The builder broke the code to show each one fails without it. The round gate is PASS. The change touches only this repo's own gate helpers under `tests/`, a comment in `check.sh` and a paragraph in `docs/CONTRIBUTING.md`.

**Open items:** none. The docs and test reviewers raised two wording nits on `docs/CONTRIBUTING.md` lines 158–159: a sentence runs past the 100-column wrap, and one phrase is dense. Neither blocks the landing.

**Decisions to confirm:**
- D1 is a `finding`, not a blocking decision or a default. Its yes at the landing records it as seen. It needs no ledger line and is no reason to escalate.

**What the person should see at the landing:**
- SHOWN: D1 — If a shard's pytest step fails without printing a `FAILED` line (a timeout, a crash, a coverage failure), the remote block misses it and `named()` names too few ids. A bisect step could then pass when it shouldn't. The old single-shard count had the same gap. The tip is still gated in full, so this is a correctness limit on the bisect, not a way to land a red tip. Catching it would mean mapping ids back to shards, which the block can't do.
- SHOWN: The remote gate's Actions budget is spent, so the builder's full `factory.py check 645` fell back to this machine. Its output was cut off before pytest's last line, though the run record names `check` as its source. The round gate record (`./check.sh --round --remote`) is PASS.

**For the person at ship:**
- Look first at `tests/failed_gate.py: named()` and the new `REMOTE_FAILURES` and `REMOTE_RED` constants. Then look at `tests/remote_gate.py`, where `summary()` and `report_red()` now print from those constants.
- No published interface is touched. `[commands] bisect_check` and `bisect_remote` keep their meaning, and a record `named()` can't read still runs the whole check.

- IMPACT: none — nothing a host or anyone holding the previous release receives changed. This is this repo's own gate helper.

`notes.md` doesn't exist, so there are no undone items.
