VERDICT: PASS

## Notes
- The gate record for round 2 is `GATE: PASS` with `Exit: 0`, so I did not run the suite myself.
- **End-to-end path:** the change is skill prose, so there is no command to run. I read the diff against the intent's Outcome and found each item in place:
  - `--retire <id> <reason> [why]` is in both skills' hint and description, in the same words.
  - Both skills read it before a bare id.
  - Step 2 goes straight to the retirement and takes only that kind's reasons. The idea skill takes an idea's or a nit's, and the bug skill a bug's.
  - A bare id and free text keep their old meaning.
  - The WAIT question is unchanged.
  - The existing refusals hold: `/sdlc:idea` stops on a `[bug]`, and `/sdlc:bug` stops on an `[idea]` or `[nit]`.
- **Round 2 additions:** `--retag` on `/sdlc:bug` was decided in D2 as "add now". D3 and D4 are open defaults, and their wording follows what they say: a bug turning into an idea loses `Severity:` and `Introduced by:`, and a nit is refused. README, FEATURES and REFERENCE match the skills.
- **Tests:** `tests/test_skills.py` adds `test_retire_is_a_flag_in_both_skills` and `test_retag_is_a_flag_on_bug_alone`. The gate ran them.
- **Evals:** no file under `evals/` mentions "retire", so no fixture needs changing.
- **checks.md:** there is none for this change, so there are no checks to read.
- **Wording:** the bug skill's argument-order paragraph has one line longer than the rest. It is cosmetic and the gate passes.

## Evidence
$ head -8 .sdlc/work/238-retire-flag/build/round-2.gate.md
GATE: PASS

## Attempt 1

Verdict: PASS
Command: ./check.sh
Build: c022e7d073f3c9a1
Exit: 0
exit: 0

$ git diff -- skills README.md docs tests (read)
exit: 0

$ grep -rln "retire" evals
(no output)
exit: 1

$ ls .sdlc/work/238-retire-flag/checks.md
No such file or directory
exit: 1
