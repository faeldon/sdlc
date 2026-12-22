# 520-autopilot-ranking-file-safe — entries

Retire 2026-12-22-2: taken in by 520-autopilot-ranking-file-safe

## [2026-12-22-9] [nit] the "… more" line gives only a count, so a cut seed the supervisor `judged` in scope, rather than the person `named`, isn't flagged in the dialog; say how many of the cut ones are judged, e.g.

Raised by the security review of 520-autopilot-ranking-file-safe, round 1: plugins/factory/scripts/autopilot.py:551: the "… more" line gives only a count, so a cut seed the supervisor `judged` in scope, rather than the person `named`, isn't flagged in the dialog; say how many of the cut ones are judged, e.g. `- … 10 more (4 judged in scope by the supervisor) in <path>`

Theme: robustness
Paths: plugins/factory/scripts/autopilot.py
Cost: S
Value: med
Raised by: 520-autopilot-ranking-file-safe (contract)
