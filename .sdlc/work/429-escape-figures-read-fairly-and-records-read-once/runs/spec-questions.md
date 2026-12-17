
Resolved from the code:
- Where the escape rate by version lives: nowhere yet. `_plugin_version()` is used only by `_cost()`'s `per_version` (`scripts/retro.py` ~984, ~1075), so R5 adds a new reading on that function.
- Whether `_on_paths()` can be changed in place: no. `factory.py`'s `on_paths()` is pinned to it (`tests/test_factory_eval.py:157`) and scores the eval's `CHANGE:` lines, so the new reading `names` sits beside it.
- Where a fixed bug's text can be read: its `Sdlc-Fixes:` line holds only severity, date, introducer and paths (`closing.py` `fix_trailers()`), so it is read from the register at the fixing change's own commit, before close retires the entry.
- Whether a per-call memo is safe: nothing in `retro()` writes a ref, and the host commands (`_evidence()`) are the only outside writers, so they run with the memo suspended. `retro.py` has no threads; `board.py` does, hence main thread only.

Decided by default, the person's call (the spec can change before approval):
- **The equal horizon:** a fixed 28 days (R5). Shorter shows versions sooner but counts fewer late-reported bugs. Longer is fairer but leaves the newest one or two versions out of every report for over a month. The youngest version's age was rejected (see Alternatives).
- **The old by-report-window rate:** kept and labelled, not replaced (R3, R4), so the scorecard's trend stays continuous. Replacing it would break the comparison with every earlier report.
- **What "names the bug or its rule" means:** a cite in either direction, either the bug's text citing the finding's `F<n>` with its change or quoting its `Class:`, or the finding holding the bug's id (R7). This is strict and will mostly read false on past history, where bugs seldom cite findings. If the person wants the review doc's `- **lead**` rule matched instead, the bug entry would need a field naming it, which is a register change outside this intent.
- **The git-process bound in R14:** set from the after-profile during the build, not fixed now, as the intent asks for the profile first.

Nits: the prompt offered no open nits on these paths, so none were taken in or left out.
