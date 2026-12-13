DECISION: ESCALATE

**Why**

The build looks complete: all three round 2 reviews PASS, both round 1 findings (the same fault) are fixed and tested, and the round check passed. I'm escalating only because D1 is a scope question (fix blank lines here or in a follow-up), which I'm not allowed to settle or confirm. I agree with its default, as the round 1 code review did, so a quick "keep" should be all it needs.

**Open items**

None. There is no unresolved CHANGE.

**Decisions to confirm**

- ESCALATED: D1: this is a scope call, whether to widen the change so a blank line no longer keeps a call whole. The intent's answered question assumes "a blank line adds none", which `notes.md` reports is not true of the code, so only you can say whether you meant blank lines to be fixed here. Keeping them unchanged matches the Outcome and the Approach.

**For the person at ship**

- **Look first:** `plugins/factory/scripts/evidence.py`, at the `#` branch of `command_parts()` and the new one-part skip condition in `_part_run()`. A single command with a comment now takes the call's exit.
- **Still reads as whole:** a comment straight after `;` or `&&`, as in `a; # c\nb` or `cd wt && # go\npython3 x`, keeps the call as one part. The round 1 behaviour review noted that the base branch counted some of these citations (such as `cd wt`). This errs toward "never ran", never toward a false "ran".
- **Tests:** they are in `tests/test_evidence_record.py`, not the `tests/test_evidence.py` the intent names; `notes.md` explains why.
- **Gate:** the recorded gate is the round check (`./round-check.sh`), not the full suite, which neither the builder nor the reviewers report running.
- **Interfaces:** the change touches no published contract.

- IMPACT: patch — the factory's evidence check now reads commands around a `#` comment as run, so there are fewer false mends and nothing for a host to do differently.

**Undone items**

- UNDONE: A blank line in a call (`cd wt\n\npython3 x`) still keeps the whole call as one part, so a citation of `python3 x` reads as never run. Agents often put a blank line between steps. A line holding only whitespace could add no part, as a comment-only line now does. → seed: A blank line keeps a call whole, so a command that ran reads as never run
