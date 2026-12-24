DECISION: ESCALATE

**Why:** The change is built to its requirements apart from one small case. A citation with two leading `cd`s is never read as its commands, against R4, so it can cause the kind of spurious stop this change is meant to remove. It is still in the code, weighed as minor, and there is no `notes.md` line carrying it. The round 1 blocking fault was fixed, all four round 2 reviewers passed, and the round 2 gate is green (`Scope: round`).

**Open items**
- `evidence.py` `_found()`: a citation with two leading `cd`s is never split into its commands (code, rounds 1 and 2, nit).
- `tests/test_evidence_record.py:2272`: the leading-`cd` test never tries the newline form (test, rounds 1 and 2, nit).

**Decisions to confirm**
- CONFIRM: D1: the build assumed a citation without `2>&1` matches a call that only adds it, including a lone call. `2>&1` only merges output, so the exit is the same, and R12 would count the refusal as a false stop. The spec says to ask before adding a reading beyond R1 to R6, and your yes at the landing does that.

**Other reasons to escalate**
- ESCALATED: look: `plugins/factory/scripts/evidence.py: _found()` — `cd a && cd b && X && Y` is refused when its commands ran as separate calls, although R4 and the Design say a second `cd` is a command like any other. Accept it as built, file it, or send it back.
  - RISK: low: a run stops on a command that did run. It never passes one that didn't, and citing or rerunning the commands clears it.

**What the person should see at the landing**
- SHOWN: the arbiter dropped the test reviewer's request for suite tests copied from real replies — R4 to R6 have suite tests on invented calls, and real history is checked only by the replay in `checks.md`, in case you read `REVIEW.md`'s rule as requiring fixtures.
- SHOWN: round 2 tightened the judge after round 1's replay figures — the one citation only the new judge took (274's `;` chain) is now refused by both. The "all 30 recorded never-run citations would now pass" figure is from round 1 and is not restated in the round 2 report.
- SHOWN: `evidence.py` is 208 lines shorter by the behaviour reviewer's count, against R13's floor of 200 — a fix sent back that adds more than 8 net lines would fail that check.

**Checks only the person runs**
- PERSON: read the replay's list of citations only the new judge takes, if it prints any, and confirm each ran. You.
- PERSON: at the next retrospective, compare spurious stops per change (0.81 now), never-run mends (23 now), escapes and rework. If escapes, rework or stops rise, the rules come back, as M36 says. You.

**For the person at ship**
- Look first at `_run_in()` in `evidence.py`. It now requires every command in a row inside a longer call to have its exit told. The spec's Design sentence saying the last exit decides no longer describes the code (D2). `plan.md` explains why: R7 decides.
- Then look at `_found()` for the order of the readings.
- I found no published interface changed. The evidence record's text is the same.

- IMPACT: patch — factory runs should stop less often on how a command was cited, and nobody has to do anything differently.
