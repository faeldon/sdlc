DECISION: READY

**Why:** The Evidence paragraph in `builder.md` and `resolver.md` now has the same new text. It tells the agent to cite a command only if its last run was unpiped, and to rerun any piped one unpiped before citing it. `CITES_GREEN` pins that wording in both prompts, and the `EVIDENCE_TAIL` assertion is kept. All three round-1 reviewers returned PASS, with no CHANGE or DECISION items. The gate record is green (`./check.sh --round --remote`, exit 0). I read the files and reviews and ran nothing myself. `evidence.py`, the mend prompt and the behaviour reviewer's prose are untouched, as the intent asked.

**Open items:** None.

**Decisions to confirm:** None. There is no `decisions.md` ledger for this change.

**What the person should see at the landing**
- SHOWN: The paragraph no longer mentions `set -o pipefail`, which follows the intent's recommended answer to its one open question. The refusal wording in `evidence.py` still names it. This is a prescription, which the intent justifies in its "Adds or removes" section.
- SHOWN: The docs reviewer left a minor wording nit at `builder.md:335`. "not before a `;`" is terse, and it suggested "and not followed by `;` in the same call". It was not carried to `notes.md` and nothing later would stop on it.

**A check only the person runs**
- PERSON: Over the next builds, check that `part-run` mends fall in `runs/mend-causes` (the retrospective counts mends by cause). If they don't fall, file `pipefail` in the agent's shell as its own seed. The person runs this at the next retrospective.

**For the person at ship:** Look first at the Evidence paragraph in `plugins/factory/agents/builder.md` and `plugins/factory/agents/resolver.md`, which must read identically. Then look at `CITES_GREEN` in `tests/test_evidence_record.py`. No published interface is touched.

- IMPACT: patch — the agents' prompts get an instruction aimed at fewer evidence mends, and nothing a holder of the previous release must do or can newly do changes.

- UNDONE: pre-existing: [context] plugins/factory/README.md:821 only points to the rules (`set -o pipefail` among them), so it stays true. The pipefail allowance is dropped from the two prompts' wording but is still real in `evidence.py`. That is intended by the intent, so there's nothing to fix. → dropped: the reviewer's own note says nothing needs fixing: the README line only points to the rules, which are unchanged, and the intent chose to drop the pipefail mention from the prompts.
