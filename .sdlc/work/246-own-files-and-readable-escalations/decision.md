DECISION: READY

**Why:** Every requirement (R1–R12) is built and tested by the reviewers' account. Round 2 is all `VERDICT: PASS`, with a green gate (`./check.sh`, exit 0). The two items kept from round 1 were made: the `AGENTS.md` mended-stops sentence, and the `--add=`/`--leave=` joining in `_ship_args()`. Nothing in the reviews says the spec was wrong. I read the decision files and the round-2 reviews; I ran no tests.

**Open items:**
- None unresolved. The round-2 nits are minor. `tests/test_sdlc.py:2727` has an unclear assertion (test reviewer). `plugins/factory/skills/land/SKILL.md:210` has a 134-character line (docs reviewer).

**Decisions to confirm:**
- SETTLED: D1: The spec's R8 only requires that a rerun after a failed commit be the same commit. `test_land_commits_the_builds_new_file_and_leaves_a_stray` in round 2 covers that rerun and asserts the exact `--add`/`--leave` flags and the commit's contents. The test reviewer confirmed it fails if the code is reverted. Ship's R3 would refuse `--add` on a path that is already staged, so the build's reading is the only one that works.

**For the person at ship:**
- **Look first at** `plugins/factory/scripts/landing.py: _ship_args()`. This is the sensitive path, and it is the one place the landing decides what to commit.
  - Check that the snapshot-only `--add` rule, the `--leave` list and the `UNSNAPPED` refusal behave as R7 and R8 describe.
  - Then look at `cmd_ship()`'s new refusals and `_stage_change()` in `sdlc.py`.
- **Published interface:** `sdlc.py ship` gains `--add PATH`, and `preflight` gains an `untracked` part. The approved spec names both under *Contracts touched*, so no escalation. Ship also now refuses an unclaimed untracked file in a hand ship.
- **Paid cases:** the skills' cases for `skills/ship/` are the person's to run (`run-cases`), as the spec's Verification says. Their result goes on `findings.md`'s `Skill evals:` line.

- IMPACT: minor — someone holding the previous release can newly name files with `ship --add`. A ship by hand now stops for an untracked file nothing claims, which an unattended landing leaves out and names, and an ESCALATE whose backticked reasons the script couldn't read is now read.

- UNDONE: `factory.py`'s `_changed_paths()` reads `git ls-files --others` without `-z`, so a snapshot names a path with an odd character (a quote, a non-ASCII byte) C-quoted, while the landing's `_ship_args()` reads `git status -z` unquoted: such a file the build wrote would be left out of the landing's commit and named in `left`, never committed unseen. Reading the snapshot's paths with `-z` would close it. → seed: Read the build snapshot's untracked paths with `-z` in `_changed_paths()`
