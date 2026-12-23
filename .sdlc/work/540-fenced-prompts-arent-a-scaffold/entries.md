# 540-fenced-prompts-arent-a-scaffold — entries

## [2026-12-23-16] [nit] `_scaffold_left()` still reads prompt lines inside a fence

A written spec whose fenced example quotes one of the spec template's own prompt lines word for word is still refused as `template text left`. The case 540 fixed, the author's own placeholder lines, is done.
Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 540-fenced-prompts-arent-a-scaffold (correctness)
