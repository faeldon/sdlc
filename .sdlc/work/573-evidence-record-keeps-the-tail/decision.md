DECISION: READY

**Why:** This is a Tier 1, prompt-only change. `builder.md` and `resolver.md` carry the same new evidence sentence, and the pinned test ties "20 lines" to `EVIDENCE_TAIL`. All three round-1 reviewers returned PASS, and the behaviour reviewer checked the wording against `_pipefail()` and `EVIDENCE_TAIL`. The gate passed twice: the full `./check.sh` and `./check.sh --round --remote`. No code, rule or check changed.

**Open items**
- None. The two NITs are style only: the sentence runs long (docs reviewer), and the `pipefail` clause leaves out the "turned off since" case (code reviewer). Both are `{docs S low}`.

**Decisions to confirm**
- There is no `decisions.md`, so there are no blocking decisions and no open defaults.

- SHOWN: the intent's open question, whether the fact cuts the pipe refusals, is unanswered — the next retrospective's `SHAPE_PIPE` counts will show it.
- SHOWN: the sentence still says "earlier in the same call" and doesn't mention `+o pipefail` turning it off — this matches the intent's wording and is a rare case.

**For the person at ship:** Look first at the evidence paragraph (*End it with `## Evidence`*) in `plugins/factory/agents/builder.md` and `resolver.md`, which should match word for word. Then look at `CITES_GREEN` and the `EVIDENCE_TAIL` check in `tests/test_evidence_record.py`. The change touches no published interface.

- IMPACT: patch — builder and resolver sessions get a clearer prompt, and nothing a host holds or configures changes.

`notes.md` doesn't exist, so there are no `- UNDONE:` items.
