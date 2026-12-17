DECISION: READY

**Why:** Every requirement R1–R15 has a test or check that would fail without it, by the test reviewer's map. Round 1 is all PASS, and the gate record is green (`./check.sh`, exit 0). The old reported-window rate, `by_way`, `trend` and the scorecard rows stay as they were, and the new readings are additive keys. The only open items are NITs and one carried-forward optimisation. The builder's person step is a read of a rendered report. It doesn't stand in for a missing test: `test_the_report_names_each_escape_reading` and the version `not_yet` test already pin the labels and the horizon line.

**Open items:**
- NIT (code reviewer): `scripts/sdlc.py` `_git()` clears `_GIT_MEMO` on a write from a non-main thread, where the local `memo` is None. Key both lines off `memo`.
- NIT (code reviewer): `_names()` can give `names` true on a one-word slug or class by coincidence. This is the spec's rule, and a test would pin it.
- NIT (test reviewer): `test_retro_commit_never_opens_the_memo` greps the function's source. A behavioural check would hold up better.
- NIT (test reviewer): `GIT_PER_CHANGE = 42` could use a comment saying it is the exact measured count.
- NIT (test reviewer): R4 said "unedited", but two pinned tests in `tests/test_bugs.py` gained keys only.
- NIT (docs reviewer): the `docs/REFERENCE.md` `bugs` paragraph at lines 1506–1527 would read better as a short list.

**Decisions to confirm:**
- SETTLED: D1: R2, R5 and R7 add keys to dicts that `tests/test_bugs.py` pins whole, so R4's "unedited" can't hold in its word. The test reviewer confirmed the edits add keys only and every old value is still asserted.
- SETTLED: D2: R1 only says `rate` gains a `by_close` reading, and `rate.by_close` counted by membership leaves `rate.previous` and `window_rate()` as pinned. Code and test reviewers both confirmed it, and the spec's Design says the new keys sit beside the old ones.

**For the person at ship:**
- Look first at `scripts/retro.py` `bugs_retro()`, `close_rate`, `_names()` and the version table.
- Then look at `scripts/sdlc.py` `git_memo()` and `_git()`, and at `_evidence()`'s memo suspension.
- Last, `render_report()`'s Escapes part, where the two readings' labels and the horizon line show.
- Do the builder's step at the landing. Read the Escapes part of a `retro_report()` on this repo. Check that the two readings are labelled as by report date and by close date, that the version table names its 28-day horizon, and that the old figure reads as before.
- The change touches no published interface the person hasn't approved. The new `retro` JSON keys are additive, and the spec's *Contracts touched* names them.

- IMPACT: minor — the retrospective report and `retro --json` newly show escapes by close window, versions over an equal horizon, and findings marked `names`. Existing figures and keys keep their meaning.

- UNDONE: The 8 repeats a change left cross a read the classifier calls a write, which empties the memo: `_workarounds()`' `git -c core.quotePath=false log …` (its verb read as `-c`), `tag --contains`/`--merged`, `for-each-ref` and `grep`. Each is a read of refs or a tree; keeping them means changing `factory.py`'s `_git_class()` and core's pinned copy together (a `-c k=v` prefix skipped before the verb, `tag --list`/`--contains`/`--merged` and `for-each-ref` kept), and `_lookback()` rereading `_change_rows()` for changes the window already sized. → seed: Keep the retro memo across `-c k=v`, `tag` and `for-each-ref` reads, in the factory's and core's pinned classifier together
