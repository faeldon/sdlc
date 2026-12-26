VERDICT: PASS

I ran the groom path and found nothing wrong. Both sides of the rebase conflict in `scripts/sdlc.py` survived the merge.

## Notes

All three checks in `checks.md` should pass. I read them and ran only their `grep` phrase tests, never the checks themselves.
- **The groom pass says its steps:** I expect it to pass. Every phrase it requires is in `skills/idea/groom.md`.
- **Status picks Groom due after Retro due:** I expect it to pass. The picks "1 to 9", pick 9 as `Groom due`, and pick 10 as `Ready to build` are all in `skills/status/SKILL.md`.
- **The docs name the groom:** I expect it to pass. `docs/REFERENCE.md`, `docs/PROCESS.md` and `README.md` hold the required text.

I did not run the landing's own gate. The gate record in `build/` is the round-2 one, and it passed. I ran no full suite.

## Evidence

- **Conflict markers:** `grep -c '^<<<<<<<\|^>>>>>>>' scripts/sdlc.py` gave 0.
- **`sdlc.py groom`:**
  - It printed the JSON facts: `last_groom: null` and `due: true`, with the reason "70 changes landed since 2026-12-23, with none yet, and 2 open seeds cite code that moved".
  - Each seed carried its baseline, `cites`, `taken_by` and `moved`. Seed `2026-12-23-21` showed `taken_by` as 614.
- **`sdlc.py groom --group "2026-12-26-46 2026-12-26-47"`:** it gave the command `/sdlc-factory:build 2026-12-26-46 2026-12-26-47`, as the spec's R7 says for a factory-enabled repo. `--group "nope"` printed "the register has no entry nope" and exited 1.
- **`sdlc.py status`:** it printed `■ Groom due: 70 changes landed since 2026-12-23, with none yet, and 2 open seeds cite code that moved  /sdlc:idea --groom`. I did not see a `Register move:` line, because this checkout has no register move to report.
- **Merged status region:** `status` sets both `a["register_move"]` (line 17665) and `a["groom_due"]` (line 17667), and prints both lines (17410 and 17412).
- **`sdlc.py config`:** it shows `groom_after_changes: 10` under `register`.
- **`tests/test_groom.py`:** 15 passed, with two workers.
