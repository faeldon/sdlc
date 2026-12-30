# Notes

> Seeds the evaluation proposes, each an unticked line for the landing to file.

## Seeds

- [x] [bug] A spike's recorded cost misses every agent a workflow started in its session: `metrics.branch_figures()` (and `read_events()`, for a change's own sessions) reads `<session>/subagents/agent-*.jsonl` by `toolUseId` alone, while a workflow's agents are written under `<session>/subagents/workflows/wf_<id>/agent-*.jsonl` with no `toolUseId`, the run's `wf_` id named in the parent transcript. Count them by that id, so `Sdlc-Spike`'s seed keys hold what a spike with ultracode spent. → seed: 2026-12-30-41
- [x] [idea] Run the paid comparison in `evaluation.md`'s *Cost*: one review round by `factory.py agent` beside the same reviewers started from one workflow at the change's worktree, replies held to a shape with a verdict field, comparing tokens per agent and whether each reply held its verdict without a mend. It settles whether a shaped reply is worth having for the factory's own `claude -p` call. → seed: 2026-12-30-42
- [x] [bug] `tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing` failed on the remote gate of 2026-12-30 (run 52745261164: `assert 'up to 0.5 seconds' in ''`) on this change's prose-only diff, and passed here by name: a timing flake on a slower runner. → seed: 2026-12-30-43
