# 817-a-landing-records-what-made-it-ask — entries

## [2027-01-01-23] [idea] Decide whether a person's second train rewrites a relanded change's `signals=`

Left undone by 817-a-landing-records-what-made-it-ask, carried forward when it landed: code: plugins/factory/scripts/landing.py:4929: A relanded change can keep the signals of the train that first committed it. `_relanded_by_person()` rewrites `signals=` only when the old commit says `by=auto` or `by=autopilot` and the new train is the person's. A change first committed by a person's train, ejected, and then taken again by a new person's train keeps the old train's reading. So does a change taken again by an autopilot train. REFERENCE.md says a relanded change has the field rewritten. Fix: rewrite `signals=` from the new train's entry whenever the change is relanded, whatever the old `by=` was, or narrow what the docs promise. Failure scenario: Person train A commits 008 with `signals=finding`, and 008 is ejected. Its finding is settled, and person train B lands 008 with no signal. The regex finds `by=person` in the commit, nothing is rewritten, and history still says `signals=finding`, so the retrospective counts a signal the landing never raised. (true, but against the spec or a recorded answer: R6 says the field is "never rewritten where `by=` isn't", and the spec's edge cases keep the earlier line for a change relanded by `auto`. The code does what the spec asks. REFERENCE.md's new line ("has it rewritten with its `by=`") promises the same, so code and docs agree. Whether a person's second train should rewrite a person's first reading is a question for the spec.)
See .sdlc/work/817-a-landing-records-what-made-it-ask/notes.md in its commit.
Raised 2027-01-01.

## [2027-01-01-24] [idea] A person's train records signal kinds only from entries of the last landing question's batch

Left undone by 817-a-landing-records-what-made-it-ask, carried forward when it landed: code: plugins/factory/scripts/train.py:1264: A person's train can record signal kinds from an older landing question than the one the person said yes to. For `--by person`, `begin_signals()` takes the `kinds` of any entry in `LAND_SHOWN`'s `changes`, and `write_shown()` keeps entries from earlier questions while their change is still open. It never checks that the change was in the last question's `batch`, or that the entry's `asked` time matches that question. Fix: read `kinds` only for a change in `shown["batch"]` whose entry was asked at `shown["asked"]`, and otherwise record `SIGNALS_NO_RECORD`. Failure scenario: Change 008 is shown with `finding,checks`. A later question is asked over 009 alone, and 008's old entry is kept. The person then begins a train over 008 and 009, and 008's commit says `signals=finding,checks` from a reading the yes never covered, when it should say `unknown`. (true, but against the spec or a recorded answer: R2 names the change's `LAND_SHOWN` entry as the source. It lists the five cases that come out unrecorded, and "not in the last batch" isn't one of them. `checks_unshown()` and `cases_unseen()` already read entries kept from earlier questions the same way. Only `--way direct` checks `shown["batch"]`. So the code follows the spec and the existing rule. The scenario needs a person's train to include a change the last question didn't ask about, and then the landing itself is the larger gap, not the field.)
See .sdlc/work/817-a-landing-records-what-made-it-ask/notes.md in its commit.
Raised 2027-01-01.

## [2027-01-01-25] [nit] Fix the "with 817's cuts" comments beside READING_GIT_BOUND and STEP_GIT_BOUND, and tighten both bounds to the measured 254 and 170 plus margin

Left undone by 817-a-landing-records-what-made-it-ask, filed as a nit when it landed: code: tests/test_train_gate.py:2041: The limits on git calls for a driven train's readings and steps go up, though the change's stated outcome is to lower them so the reads can't creep back. `READING_GIT_BOUND` rises from 255 to 267 and `STEP_GIT_BOUND` from 171 to 187, and the comments record measured counts (254 and 170) above the earlier 242 and 156. Only `TRAIN_GIT_BOUND` in tests/test_train.py goes down. Fix: find out why the readings and the landing step now make more git calls, then remove the extra calls or set each bound to the new count, not to the count plus headroom. Failure scenario: A later change adds up to 13 git calls to the readings, or 17 to a landing step. The gate still passes, which is the creep the intent says the lowered bounds would stop. (true, but against the spec or a recorded answer: R15 sets these two bounds to "the measured figure plus their comments' margins, wherever the figure falls", and only `TRAIN_GIT_BOUND` to its exact count. I measured the base commit: 254 reading calls and 170 step calls, the same as with the change. So the change adds no git calls here, and the builder applied R15's rule as written. One thing is real: the new comments say "with 817's cuts", but the cuts don't reach these paths. That's a wording nit, not a defect.)
See .sdlc/work/817-a-landing-records-what-made-it-ask/notes.md in its commit.

Theme: tests
Paths: tests/test_train_gate.py
Cost: S
Value: low
Raised by: 817-a-landing-records-what-made-it-ask

## [2027-01-01-26] [nit] `--signals` given without `--begin` is silently ignored.

Raised by the code review of 817-a-landing-records-what-made-it-ask, round 1: plugins/factory/scripts/train.py:850: `--signals` given without `--begin` is silently ignored. `--way` in the same situation is refused ("--way goes with --begin alone"), so a mistyped call gets no warning. Refusing it the same way would match.

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 817-a-landing-records-what-made-it-ask (correctness)

## [2027-01-01-27] [nit] the two bounds that rose (267 and 187) no longer guard the dropped reads; drive one step through `change_entry`, or state in the comment that only `TRAIN_GIT_BOUND` guards them

Raised by the test review of 817-a-landing-records-what-made-it-ask, round 1: tests/test_train_gate.py:1: the two bounds that rose (267 and 187) no longer guard the dropped reads; drive one step through `change_entry`, or state in the comment that only `TRAIN_GIT_BOUND` guards them

Theme: tests
Paths: tests/test_train_gate.py
Cost: S
Value: med
Raised by: 817-a-landing-records-what-made-it-ask (correctness)
