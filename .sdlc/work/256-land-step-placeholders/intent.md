---
id: 256
slug: land-step-placeholders
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T08:07Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-27
depends_on:
serves: [O6]
origin: self
opened_by: autopilot
---

# 256 — A landing's stop record copies absolute paths into the committed change folder

## Problem

When a landing stops, it writes `runs/land-step.md` in the change's folder, and that folder is committed with the change. Each problem goes on its own `- PROBLEM:` line, and `land_step_text()` copies the problem text exactly as it came, with only its whitespace collapsed. The problems come from the callers in `landing.py`. Often a problem is a refused command's stderr. For example, `sdlc.py ship` refuses with "ran the change's own code: <absolute path>", so this machine's home directory ends up in the committed folder. `test_nothing_in_the_repo_is_forbidden` then fails the next gate until someone removes the record by hand. The review of 246-own-files-and-readable-escalations found this.

The factory already has a way to keep this machine's paths out of the records it commits: `_placeholders()` in `factory.py`. The gate record, the check record and the stored replies all go through it, but `_record_land()` never calls it.

## Outcome

`runs/land-step.md` never holds an absolute path from this machine. In each `- PROBLEM:` line, the main checkout, the given root, the home directory and the temp directory become the same marks (`<path-to-clone>`, `<home>`, the temp mark) that the other committed records use. Any shape the repo's scan refuses is also replaced (`_defused()`). A landing that stops on a refusal naming an absolute path leaves a record that `test_nothing_in_the_repo_is_forbidden` accepts. A test pins this.

## Approach

In `plugins/factory/scripts/factory.py`, `_record_land()` passes each problem through `_placeholders(p, root)` before it hands them to `land_step_text()`. This is one place, and every caller goes through it: the stops, ejections and train stops in `landing.py`. `land_step_text()` stays a pure formatter, and `read_land_step()` and the board's copy of it read the lines the same way as before. `landing.py` is not changed: open changes 250 and 252 both edit it, and the fix belongs where the record is written.

Add a test in the factory's tests:
- Call `_record_land()` with a `stop` whose problem names a path under the repo root and one under `Path.home()`.
- Assert that the written `runs/land-step.md` holds the marks and no absolute path.
- Assert that the `forbidden()` patterns of `tests/test_nothing_local.py` find nothing in it.
