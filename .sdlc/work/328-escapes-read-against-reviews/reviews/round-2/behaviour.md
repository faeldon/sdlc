VERDICT: PASS

## Notes

**The end-to-end path.** This change builds no command and has no spec, so the closest path is recounting the reading from history. The rework touched `.sdlc/REVIEW.md` and rewrote answer 3 in `notes.md`, so I rechecked those on a new scratch clone checked out just before the `Retrospective 2026-12-07` commit.

**Answer 3.** The figures match history:
- **Any exposure:** 1.10.0 2/36 (0.06), 1.11.0 4/26 (0.15), 1.12.0 7/51 (0.14), unrecorded 13/83 (0.16).
- **Equal 3 days:** 2/36 (0.06), 1/26 (0.04), 7/36 (0.19), 8/83 (0.10).
- **Exposure:** 48 of the 51 changes on 1.12.0 had 3 days or fewer, and none had 15.
- **Claude Code versions:** they match the table, and every 1.12.0 change ran on 2.1.323 or later.
- **Where the escapes came from:** 1.12.0's 7 come from 237, 244 and 249, all reported 2026-12-04, 0 to 2 days after close. 1.11.0's 4 come from 216 and 227.

The conclusion now says the data can't settle whether the rise follows the version. The cause paragraph and the filing-sweep sentence before the three answers say the same.

**The changes kept from round 1.** All four are made:
- Answer 3 and the cause paragraph are corrected, as above.
- The agent-reply bullet in `REVIEW.md` now names `evidence.py`, `factory.py` and `landing.py`. The functions concerned are in those files.
- "the board" is gone from the two-versions bullet.

**`checks.md`, read and not run:**
- **The review doc names the four recurring kinds of escape:** I expect it to pass. All four bold titles are in the `.sdlc/REVIEW.md` diff, spelled as the check looks for them.
- **The guide for every host is unchanged:** I expect it to pass. `guide/review.md` is not among the modified files.

**The suite.** The round's gate record, `build/round-2.gate.md`, is a PASS with `Scope: round`. I ran only the two doc test files, and 137 tests passed.

**Not rechecked this round.** I did not recount the escape table or the question counts, which round 1 checked and the rework's report doesn't list as changed.

My first run of the version script failed on a mistake in the script itself, which I fixed before the run cited below. The scratch clone and script are in a temporary directory outside the repo.

## Evidence

$ git status --short
$ S=<tmp>/tmp.8mtrkgSlfv; perl -pi -e 's/^cfg = sdlc.load_config\(home\)$/cfg = sdlc.load_config(home)[0]/' $S/versions.py && uv run --no-project --quiet --with python-frontmatter --with PyYAML python $S/versions.py "$PWD"/scripts/sdlc.py $S/clone
$ uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
$ grep -nE "def (cited_commands|evidence_problems|unrecovered|read_proposals|split_draft)\b" plugins/factory/scripts/*.py
