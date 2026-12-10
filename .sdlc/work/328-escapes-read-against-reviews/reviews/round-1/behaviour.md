VERDICT: PASS

## Notes

**The end-to-end path.** This change builds no command and has no spec, so the closest path is recounting the reading from history. I ran the retrospective's own `bugs_retro()` on a new scratch clone, checked out just before the `Retrospective 2026-12-07` commit. These figures in `notes.md` match:

- **Window:** 20 escapes over 51 changes (0.39, previously 0.09), 16 of them factory, 9 untraced. The 14 introducing changes and their bug ids match the table.
- **Age of the introducers:** 7 escapes came from changes closed in the window and 13 from older ones.
- **Filing:** retro counts 29 reported bugs, and 9 of the 20 escapes have `Origin: host`. A tenth text match is prose inside the entry for 2026-12-04-31.
- **The 25 bugs with a 2026-12-04 id:** my count of these came from a looser filter that held 31 bugs, not retro's 29. I did not separately confirm that all 25 are among the 29.
- **Questions per change:** 1.33 against 0.23 in the window, 1.28 against 0.61 at Tier 2, and 1.0 against 0.52 at Tier 1. The `n` values match, as does 6 of 10 introducers being asked nothing.
- **Versions:** the four rows of the version table match, as do the 145 older changes with 19 escapes, 14 of them within 15 days.
- **Tier and depth:** 13 of the 14 introducers are Tier 2 and 249 is Tier 1. `count.py` prints no tier for 014 and 015; `records.py` reads Tier 2 from their intents.
- **Records:**
  - The only `- DROPPED:` line in the introducers' folders is in 103.
  - 244's F2 and F8 are `minor`, and 077's F4 is `recorded`.
  - 249's D2 was confirmed at the landing, and 216's D8 default was confirmed.

I did not re-judge every "named / nearby / none" call or how each bug is assigned to a recurring kind. I also did not recount the "7 and 5 findings on the escaped bugs' paths" for 216 and 244.

**Intent outcomes.**
- `notes.md` holds the table and the three answers with their counts.
- `.sdlc/REVIEW.md` gains four bullets, one for each recurring kind.
- The recommendations are unticked items.
- Only `.sdlc/REVIEW.md` and the change folder differ in the worktree, so no code, skill or agent was edited.

**`checks.md`, read and not run:**
- **The review doc names the four recurring kinds of escape:** I expect it to pass. All four bold titles are in the `.sdlc/REVIEW.md` diff, spelled as the check looks for them.
- **The guide for every host is unchanged:** I expect it to pass. `guide/review.md` is not among the modified files.

**The suite.** The round's gate record, `build/round-1.gate.md`, is a PASS with `Scope: round`. I ran only the two doc test files, and 137 tests passed.

One `git grep` of mine failed first because its revision pattern ended in `$`. The corrected command is cited below. My scratch clone and scripts are in `<tmp>/tmp.C5gn1EQpx1`, outside the repo.

## Evidence

$ git status --short
$ git diff
$ git clone --quiet --no-checkout . <tmp>/tmp.C5gn1EQpx1/clone && git -C <tmp>/tmp.C5gn1EQpx1/clone checkout --quiet -B main 53830318f3da2f9168b8d86907c657fba1ea4477^
$ uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.C5gn1EQpx1/count.py "$PWD"/scripts/sdlc.py <tmp>/tmp.C5gn1EQpx1/clone
$ uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.C5gn1EQpx1/records.py "$PWD"/scripts/sdlc.py <tmp>/tmp.C5gn1EQpx1/clone
$ uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.C5gn1EQpx1/lines.py "$PWD"/scripts/sdlc.py <tmp>/tmp.C5gn1EQpx1/clone
$ uv run --no-project --quiet python <tmp>/tmp.C5gn1EQpx1/more.py <tmp>/tmp.C5gn1EQpx1/clone
$ git -C <tmp>/tmp.C5gn1EQpx1/clone grep -h -e "^- \[.\] D8 " "main^{/^Close 216-autopilot}^1" -- .sdlc/work/216-autopilot/decisions.md
$ uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
