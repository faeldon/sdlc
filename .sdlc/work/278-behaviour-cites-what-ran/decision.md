DECISION: READY

**Why:** The change is Tier 1 and does what the intent's Outcome asks. The behaviour brief now says twice that a file read with Read is named in prose and never cited as a command. `evidence_problems()` words the refusal for a never-run `cat`, `head`, `tail` or `sed -n` of a file. Tests cover both. All three round-1 reviewers returned PASS, the gate record shows `GATE: PASS`, and what passes is unchanged.

**Open items:**
- None. The only findings are two low-severity NITs from the code reviewer:
  - `tests/test_evidence_record.py:922` has unused names in an assert message.
  - `factory.py:2500` special-cases `sed -n` inline instead of using one tuple of prefixes.

**Decisions to confirm:**
- SETTLED: D1: The refusal is worded by the command's shape, as the intent's Constraints require (what passes and the record's format stay unchanged). Round 1's code and behaviour reviews both found the "if you read it with Read" wording correct either way and raised no counter-decision.
- SETTLED: D2: The builder's brief is left alone. This is the intent's own open question, no builder has hit the case, and the new refusal wording explains it for every role. Round 1's code review found this reasonable.

**For the person at ship:**
- Look first at `evidence_problems()` and `_reads_a_file()` in `plugins/factory/scripts/factory.py`, then at the two added sentences in `plugins/factory/agents/reviewer-behaviour.md`.
- The intent's Approach said the session's Read calls were available, but `session_calls()` keeps only Bash calls. The refusal therefore fires on the command's shape, not on a recorded Read call, which is D1.
- No behaviour prompt part hands the reviewer the gate record, so none was changed.
- The change touches no published interface, destructive operation or secret.

- IMPACT: patch — a behaviour reviewer that cites a file it read now gets a clearer refusal, and a mend fixes it once. Nothing anyone receives changes otherwise.

`notes.md` does not exist, so there are no undone items to dispose of.
