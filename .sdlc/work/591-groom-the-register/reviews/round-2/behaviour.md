VERDICT: PASS

- FINDING: Seed 2026-12-24-21 (cites bare `inbox.md`) still reads as moved. That comes from `templates/inbox.md`, a real file outside `.sdlc/work/`, which the suffix match is meant to catch. It is not the kept noise, so I raised no CHANGE for it.

## Notes
- **Kept change from round 1:** the rework made it. `_cites_path()` now ignores any path under `work_rel()` unless the cited path starts with that prefix. `tests/test_groom.py` has a new test (around line 664) in which a bare `plan.md` or `inbox.md` is not moved by a change touching only its own folder or the register. The fixture also has a landed change that touches `.sdlc/work/001-edit-store/plan.md`.
- **Check "The groom pass says its steps":** I expect it to pass. It greps `skills/idea/groom.md`, which this round's rework didn't touch (it changed `sdlc.py` and `test_groom.py`). I did not run it.
- **Check "Status picks Groom due after Retro due":** I expect it to pass. It greps `skills/status/SKILL.md`, which the rework didn't touch. I did not run it.
- **Check "The docs name the groom":** I expect it to pass. It greps `REFERENCE.md`, `PROCESS.md` and `README.md`, which the rework didn't touch. I did not run it.
- **Gate:** the record `build/round-2.gate.md` is `GATE: PASS` (`Scope: round`). I did not rerun it.

## Evidence
I ran `sdlc.py groom` on this repo, which is the end-to-end path.

- **Seed 2026-12-24-4 (cites `plan.md`):** it now shows `moved: false` with no changes listed. Round 1 listed changes 536, 543, 546 and 549 for it.
- **Seed 2026-12-24-21 (cites `inbox.md`):** it still shows one change, 586. I checked git history for `inbox.md` paths. Apart from `.sdlc/work/inbox.md` and the old `work/inbox.md`, only `templates/inbox.md` and `tests/fixtures/board/changes/inbox.md` exist, so the match is a real file.
- **Counts:** 34 seeds in total, down from the 23 moved and 14 counted in round 1. `groom_due` now lists 7 moved ids. All 7 cite real source files, such as `evidence.py`, `factory.py`, `github.py` and a factory tune path. Seeds with `taken_by` set to an open change are excluded from the due list.
- **Test:** I ran `pytest tests/test_groom.py -q -n 2`. All 15 tests passed, including the new bare-`plan.md` and bare-`inbox.md` test.
