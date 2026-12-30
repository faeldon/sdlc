The glob is `subagents/agent-*.jsonl`, so transcripts under `subagents/workflows/` aren't read. That matches the new README claim.

VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:1371: the paragraph is dense. Splitting the spike half into its own paragraph would be easier to scan. {docs S low}
- Done well: both `tool:Workflow` markers in FEATURES.md now read `keep`, and none is left `unevaluated`. The README paragraph gives the reasons and names the cost-record gap. I checked that gap against `metrics.py`, which globs only `subagents/agent-*.jsonl`, so it holds.
- I read the diff, `intent.md`, FEATURES.md, the factory README, the `DISABLE_WORKFLOWS` mentions and `metrics.py`'s subagent globs. AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md name nothing the diff changes. I did not read the AGENTS.md or CLAUDE.md files above the changed paths beyond the project instructions in my context. I did not read `evaluation.md` or `notes.md`.
