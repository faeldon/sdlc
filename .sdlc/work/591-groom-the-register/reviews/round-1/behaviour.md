VERDICT: PASS

## Notes
- **checks.md, "The groom pass says its steps" (R19):** I expect it to pass. Every required phrase is in `skills/idea/groom.md`. I tested each one against the whitespace-collapsed text with `grep -F`, which is the same test the check does. I did not run the check itself.
- **checks.md, "Status picks Groom due after Retro due" (R20):** I expect it to pass. All three strings are in `skills/status/SKILL.md`.
- **checks.md, "The docs name the groom" (R21):** I expect it to pass. All the required strings are in `docs/REFERENCE.md`, `docs/PROCESS.md` and `README.md`.
- **Gate:** `build/round-1.gate.md` shows PASS (`./check.sh --round --remote`, round scope, exit 0). I did not rerun the gate or the suite.
- **Not run:** I did not run the file-backend or GitHub-issues paths of `inbox-commit --groomed` (R12–R14), because they write. I read the spec's checks for them and left them to the gate's tests.

## Evidence
I ran `sdlc.py groom` against this repo's own register, which is the closest real path to what the spec describes.
- **Exit and output:** it exited 0 and printed one JSON object. The top level has `last_groom` (null), `due`, `factory` and `seeds`.
- **Seeds:** each seed has `id`, `kind`, `title`, `age_days`, `baseline` (sha, date, and `from` as `filed` or `updated`), `cites`, `changes`, `names_touched`, `gone`, `named_by`, `taken_by` and `moved`. That matches R5.
- **Writes:** `git status` showed only the builder's own edits. The command wrote nothing, as R6 requires.
- **Unknown id:** `groom --group "zzz"` printed "the register has no entry zzz" and exited 1, as R7 requires.
- **Real ids:** `groom --group "2026-12-23-21 2026-12-24-4"` gave `groups` with `/sdlc-factory:build 2026-12-23-21 2026-12-24-4`. The factory is enabled here, so that is the expected form.
- **Moved seeds (R11):** the 14 ids in `due.moved` are a subset of the seeds the report marks `moved` (23 in all).
- **Status line (R10):** `sdlc.py status` printed `■ Groom due: 66 changes landed since 2026-12-23, with none yet, and 14 open seeds cite code that moved  /sdlc:idea --groom`. It sits in the nudge block right after the `■ Factory: enabled` line. I did not check that it comes after a `Retro due` line, because no such line appeared in this repo's output.
- **Skill file:** `skills/idea/groom.md` exists beside `SKILL.md`.
