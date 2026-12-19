DECISION: ESCALATE

**Why:** The build matches the intent, and all three round-1 reviews (code, behaviour, docs) are `VERDICT: PASS` with a green gate. D1 is a default about scope: it keeps the old mend cause `never-run` instead of adding a new one. I may not settle it, and the change closes #472, so I may not CONFIRM it either. It stays with the person.

**Open items:** None. No reviewer left a CHANGE open. The two NITs (below) are minor.

**Decisions to confirm:**
- ESCALATED: D1: The build kept the mend cause as `never-run`, so `MEND_CAUSE_NAMES`, core's pinned copy and the retro's counts stay as they are, and the retro can't count unsplit-citation cases apart. A new `unsplit` cause would widen the change into core's pinned copies. That is a choice about scope, so only the person can make it.

**What the person should see at the landing:**
- SHOWN: Two minor NITs from round 1 — `plugins/factory/agents/reviewer-behaviour.md` (about line 143) has one line well over the file's ~100-column wrap, and the intent's Outcome says the tests are in `tests/test_evidence.py` when they went into `tests/test_evidence_record.py`. Neither affects behaviour.
- SHOWN: The new refusal reads `CITED_NEVER_RAN` and `CITED_UNSPLIT` together. It names the whole call, the reason it couldn't be split, and the fix, which is to run the command on its own. Nothing refused today now passes.

**For the person at ship:** Start with `plugins/factory/scripts/evidence.py`: `_split()`, `_unsplit_run()` and the `CITED_UNSPLIT` branch of `evidence_problems()`. That branch is reached only after the old checks. Then read the prompt sentence in `builder.md`, `resolver.md`, `reviewer-behaviour.md` and `mend.md`, and the tests in `tests/test_evidence_record.py`. The change touches no published interface.

- IMPACT: patch — a refusal's wording and a prompt sentence improve, and nothing anyone holding the previous release receives changes.

`notes.md` doesn't exist, so there are no undone items to dispose of.
