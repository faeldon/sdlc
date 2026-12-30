DECISION: READY

## Why
This is a prose-only change with no code edits. `evaluation.md` weighs the Workflow tool against the factory's loop and against the spike, part by part. Both halves end with a **keep** verdict. Both `tool:Workflow` markers in `docs/FEATURES.md` now read `keep`, and the factory README explains the choice. Both reviewers returned PASS with nit-level notes only. The one ledger line, D1, is a `finding`, so it needs no action. I read the reviews, `notes.md` and `decisions.md`, but not `evaluation.md` or the diff itself.

## Open items
- None. The two nits are cosmetic: the README paragraph is dense (docs reviewer), and the third seed in `notes.md` is unrelated to the Workflow tool (code reviewer).

## Decisions to confirm
- None. D1 is a finding for the person to see, not a blocking decision or a default.

## What the person should see at the landing
- SHOWN: D1, a spike's recorded cost leaves out every agent a workflow started. The cost reader (`metrics.py`) looks only under `subagents/agent-*.jsonl`, so a spike run with ultracode under-reports what it spent. A reviewer checked this against the code. — it limits how far the recorded `Sdlc-Spike` cost can be trusted.
- SHOWN: the evaluation's paid comparison for the factory's own `claude -p` call is written as unknown, with the person to run it. — nothing in the evaluation settles it without paid runs.

## PERSON
- PERSON: run the paid comparison in `evaluation.md`'s *Cost*, one review round by `factory.py agent` beside the same reviewers started from one workflow. Only the person can start it, since the change forbids agents from starting paid sessions.

## For the person at ship
- Read `evaluation.md` first, then the two marker lines in `docs/FEATURES.md` and the new paragraph in `plugins/factory/README.md`.
- The change touches no published interface.

- IMPACT: none — documentation and feature-map markers only. Nothing anyone receives changed.

## Undone items
- UNDONE: [bug] A spike's recorded cost misses every agent a workflow started in its session: `metrics.branch_figures()` (and `read_events()`, for a change's own sessions) reads `<session>/subagents/agent-*.jsonl` by `toolUseId` alone, while a workflow's agents are written under `<session>/subagents/workflows/wf_<id>/agent-*.jsonl` with no `toolUseId`, the run's `wf_` id named in the parent transcript. Count them by that id, so `Sdlc-Spike`'s seed keys hold what a spike with ultracode spent. → seed: Count workflow agents in a spike's recorded cost
- UNDONE: [idea] Run the paid comparison in `evaluation.md`'s *Cost*: one review round by `factory.py agent` beside the same reviewers started from one workflow at the change's worktree, replies held to a shape with a verdict field, comparing tokens per agent and whether each reply held its verdict without a mend. It settles whether a shaped reply is worth having for the factory's own `claude -p` call. → seed: Paid comparison of a review round by factory.py agent against one started from a workflow
- UNDONE: [bug] `tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing` failed on the remote gate of 2026-12-30 (run 52745261164: `assert 'up to 0.5 seconds' in ''`) on this change's prose-only diff, and passed here by name: a timing flake on a slower runner. → seed: Flaky timing in test_a_hand_gate_gives_up_after_its_wait_and_records_nothing (it doesn't start with `pre-existing:`, so it can't be filed as a bug)
