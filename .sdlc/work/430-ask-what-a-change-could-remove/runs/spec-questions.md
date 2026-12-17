
Resolved:
- "Which countable signals make a repeat patch?" Resolved: the same path, excluding tests and records, touched by 3 or more of the window's closed changes whose close dates fall within 7 days; once the window has 6 or more changes, a path touched by more than a third of them is left out, as hotspots cover those. Declared `reworks:` chains of two or more links also count. Theme and function were rejected (see Alternatives). The thresholds are constants in `retro.py`; push back if 3 changes and 7 days are wrong.
- "Is added-against-removed counted from the plugin's own files only, or from a host's rules too?" Resolved from the code's precedent (`_growth()`, `_own_repo()`): every repo counts its own review, policy and process docs and its own template overrides, read from its own history. The plugin's guides and `templates/` are counted only in the plugin's own repo, since a host's history doesn't hold them.

Left for the person:
- **Start refusals, and "naming each rule that caused stops".** No record shows which `start` refusal fired, or which rule caused a stop, so this spec marks both `unmeasured` (R9) instead of counting them, which departs from the intent's Outcome. To count them instead, a change would first have to give each refusal a name the run records. That is a larger change, and it could be proposed as a seed.
- **Tests versus `checks.md`.** The intent's Outcome says "a test pins the template's prompt and the brief's clause". This spec puts those pins in `checks.md` (R1, R3, R4, R5, R11, R13), because the process doc's *Acceptance* sends a sentence that only a deliberate revert could remove there, not into the suite. If you want them in the suite anyway, R1 and R4 become `tests/test_defaults.py` tests.
- **The section's heading, `## Adds or removes`.** Rename it if you prefer, for example `## What could go instead`. Nothing reads it, so the name is free.

Nits: none were offered, and none were taken in.
