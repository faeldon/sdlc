VERDICT: PASS

I did not run either skill, since they are model-driven. I checked the specified behaviour against the skill text and the new test.

The change does what the intent's Outcome says:
- **Argument order:** `--retire <id> <reason> [why]` is read first in both skills, ahead of a bare id. A bare id still edits (or retags), and free text still files a new entry.
- **Step 2 bullets:** each skill's `--retire` bullet asks no other question and takes only that kind's reasons.
  - Idea: `duplicate`, `superseded`, `declined`, plus a nit's `stale` and `wontfix`.
  - Bug: `duplicate`, `not-a-bug`, `wontfix`, `cant-reproduce`.
- **Wrong kind:** a bug given to `/sdlc:idea --retire` names `/sdlc:bug --retire` and stops. An idea or nit given to `/sdlc:bug --retire` names `/sdlc:idea --retire` and stops.
- **Hints and descriptions:** both name `--retire` in the same words, and the README, REFERENCE and FEATURES docs say so too.
- **Unchanged:** the single WAIT, the approval question, the `Retire <id>` commit and the `inbox-commit` path.
- **`--themes`:** still read as before.

## Notes
- `checks.md` does not exist for this change, so there is no check to read.
- The gate record `build/round-1.gate.md` shows Attempt 1 FAIL and Attempt 2 `GATE: PASS`. The Attempt 1 failure was in `tests/test_train.py` and `test_autopilot_run_lands_a_seed_through_real_subprocesses`, files this change didn't touch. It reads as timing on a loaded machine (its 1276-second run, a gate that never started). It passed on the second attempt.
- No `evals/` fixture mentions retire, so none needed updating.
- The intent's two open questions are unanswered, and the build chose to keep "retire" on a bare id and add no `--retag`. REFERENCE.md says a bare id still asks edit-or-retire. The intent doesn't make these blocking, so I raised no DECISION.

## Evidence
$ git status --short; git diff HEAD --stat
```
 M README.md
 M docs/FEATURES.md
 M docs/REFERENCE.md
 M skills/bug/SKILL.md
 M skills/idea/SKILL.md
 M tests/test_skills.py
?? .sdlc/work/238-retire-flag/
 6 files changed, 76 insertions(+), 14 deletions(-)
```
exit: 0

$ git diff HEAD -- skills README.md docs tests; grep -n "^## Attempt\|^Verdict" .sdlc/work/238-retire-flag/build/round-1.gate.md
```
(diff as read above)
3:## Attempt 1
5:Verdict: FAIL
96:## Attempt 2
98:Verdict: PASS
```
exit: 0

$ head -30 .sdlc/work/238-retire-flag/build/round-1.gate.md
```
(shows the file's tail ending "These plugin directory checks do not change the result below." and the plugin validation passing, then "GATE: PASS", then "## Attempt 1 … Verdict: FAIL … Exit: 1")
```
exit: 0

$ uv run --group dev pytest tests/test_skills.py -q -k "retire"
```
...                                                                      [100%]
3 passed, 497 deselected in 0.06s
```
exit: 0

$ grep -rln "retire" evals | head
```
(no output)
```
exit: 0

$ ls .sdlc/work/238-retire-flag/checks.md
```
ls: .sdlc/work/238-retire-flag/checks.md: No such file or directory
```
exit: 1
