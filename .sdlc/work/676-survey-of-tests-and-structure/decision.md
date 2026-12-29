DECISION: READY

**Why:** All 17 requirements are built and tested by the reviewers' account. Round 1 is all `VERDICT: PASS` with no Critical, High or Required finding. The round gate is green, and `survey` and `survey-report` are in neither `READ_ONLY` nor `ALLOW_RULES`. The builder broke each requirement's test to show it can fail, and `checks.md` covers R13 and R17. The person's one paid run of `/sdlc:survey` can't be a repo test: it needs live model agents, and no `Agent(<type>)` form is documented to check against. It stands in for nothing the repo could run, so it needn't escalate.

**Open items**
- None. The code reviewer's two nits and the docs reviewer's one wrap nit are all minor.

**Decisions to confirm**
- SETTLED: D2: R4 says `--paths` keeps only the clusters and units under the given paths, and the Design aims the survey there. Narrowing before the `--tests` and `--code` cut is the only order that gives the top three under those paths. `test_survey_narrows_by_paths_and_counts_its_runs` pins it, and the code reviewer judged it sensible.
- CONFIRM: D1: R5 says the preview "lists every unit with its figures", but the Design says it is kept under 40 lines and "says how many more there are". The build shows figures for the first three and names the rest on one line. Round 1's rewritten test (thirty of each) pins the 40-line cap. The person's yes at the landing is enough: it changes only how many figures show, and every unit still appears.

**What the person should see at the landing**
- SHOWN: Review nits left in the review files and not in `notes.md`: `retro.survey()` calls `_last_rows` on a commit that holds no report, which is harmless. The `drifted` output field is built but never read. One line in `docs/REFERENCE.md` (around line 2870) runs overlong. — they are minor, and none stops a later run.
- SHOWN: `plan.md` is still the unfilled scaffold. — it is the builder's choice in a factory build and owes nothing.

**A check only the person runs**
- PERSON: Run `/sdlc:survey` once in a session, about 15 paid agent runs at the default size. Check that `Agent(Explore)` spawns without a prompt, that the checkers' verdicts and corrected figures reach the report, and that the `/sdlc:idea` lines print with nothing filed. The maintainer runs it.

**For the person at ship**
- Look first at `scripts/retro.py` (`survey()`, `cmd_survey()`, `cmd_survey_report()`) and `skills/survey/SKILL.md` (5,667 bytes, one WAIT, `Write` only after it).
- Then look at the retro skill's removed pruning paragraph and its two new end lines.
- The change adds no published interface the person hasn't approved. The new commands and skill are named in the approved spec.

- IMPACT: minor — someone holding the previous release can now run `/sdlc:survey`, `sdlc.py survey` and `sdlc.py survey-report`. The retrospective points at the survey in place of its pruning seed, and nothing existing breaks.

There are no unticked `- [ ]` items in `notes.md` (the file doesn't exist), so no `UNDONE` lines.
