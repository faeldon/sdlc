# Decisions

- [x] D1 (builder round 1, default): R12's cap: keep it at the measured 22 rather than the spec's 20? Going ahead with 22 (`PROSE_CAP`) unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: cap at 22 — every file is picked for a reason R9 names (6 `ALWAYS`, 3 naming `cmd_verdicts`, 8 reading a docstring or source, 5 reading `factory.py`'s text or bytes); still well under 35 as a code change and 51 in 327
  - OPTION: narrow R9 to reach 20, e.g. count a `__doc__` read only when it is on the changed script's own module — drops `test_metrics.py` (`metrics.__doc__`) and `test_host_cases.py` (`sdlc.…__doc__`); deciding which module a chain belongs to is a new guess, and a wrong one misses a real reader
  - WHY: the spec says to pin the measured count if it is lower; it came out higher, and reaching 20 would mean changing R9 itself
- [x] D2 (builder round 2, default): R12's cap: keep it at the measured 27 rather than the spec's 20? Going ahead with 27 (`PROSE_CAP`) unless told otherwise. This is D1's figure, updated, not a new call. → decided: the assumed default, confirmed
  - OPTION: pin the cap at 27 — each extra file has a reason (R9's readers, plus source readers through a listing added in round 1); it misses the spec's 20, and the real pick is 28 because the cap leaves out `test_round_tests.py`
  - OPTION: narrow the docstring and source readers to reach 20 — meets R12 as written, but it needs a new guess about which script a test reads, and a wrong guess drops a real test
  - OPTION: replace the fixed cap with "fewer than the same definition changed as code" (35 on this checkout) — survives new tests and further widening, but promises less than the spec did
  - WHY: the measured count came out above 20, and the round 1 fixes that stopped tests being dropped raised it from 22 to 27
- [x] D3 (approver round 3, look): `.sdlc/round-tests.py: _arguments()` — an important correctness finding is still open. `_f(base / "ship")` or `_f(r / "skills" / "ship")`, with a local `base` or `r`, reads as a scratch folder, so a listing test is silently left out of the round. → decided: seen
- [x] D4 (approver round 3, look): reconsider the approach — R3 treats a folder the selector can't read as scratch, so every Python shape its hand-written reader doesn't follow silently drops a test, and the spec's rule should change rather than gaining one more shape in the code. → decided: seen
