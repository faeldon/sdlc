DECISION: READY

**Why:** The new rule reads a reviewer's or approver's default as built when it names a builder default the build follows. It is in both `factory.py` (`unbuilt_answers()` with `echoes_followed_builder()`) and core's pinned copy in `run_records.py`. The tests use the real 594 and 588 ledgers and fail without the rule. The code and docs reviewers and the behaviour check all returned PASS, and the round gate is green. The decide skill and the factory README are updated to match.

**Open items:** None. The only notes are four low-value nits, already filed as minor in `findings.md`.

**Decisions to confirm**
- SETTLED: D1: The intent's Outcome says a reviewer default naming a builder line whose answer changed "reads as today" (unbuilt). The build follows that, and the test cases D5 and D13 pin it. The Approach's "or one built after its raise" is looser, and the builder's choice of the Outcome is the safer reading.
- SETTLED: D2: The Outcome counts only builder lines that were kept, confirmed or settled. A builder line still open therefore leaves the echo as `kept`, which test case D12 pins. `ask` also says `decide` while any line is open.

**What the person should see at the landing**
- SHOWN: Core's `run_records.unbuilt()` carries a pinned copy of the rule, and a test keeps the two copies in agreement — the board and `status` read the same as `ask`.
- SHOWN: Both builder defaults (D1 and D2) were settled by the approver, not by the person. They are reading-rule choices that the intent's Outcome already answers.

**For the person at ship**
- Look first at `echoes_followed_builder()` and the new `continue` in `unbuilt_answers()` in `plugins/factory/scripts/factory.py`, then at its copy in `scripts/run_records.py`.
- Then look at the three new tests, and at the one-line wording changes in `plugins/factory/skills/decide/SKILL.md` and `plugins/factory/README.md`.
- The change touches no published interface the person hasn't approved.

- IMPACT: patch — `ask --answered` now says `ship` where it said `rebuild` for an echoed, already-built default. Nothing anyone must do differently changed.

`notes.md` doesn't exist, so there are no undone items.
