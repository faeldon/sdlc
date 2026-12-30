# 698-workflow-tool-weighed — entries

## [2026-12-30-41] [idea] Count workflow agents in a spike's recorded cost

Left undone by 698-workflow-tool-weighed, carried forward when it landed: [bug] A spike's recorded cost misses every agent a workflow started in its session: `metrics.branch_figures()` (and `read_events()`, for a change's own sessions) reads `<session>/subagents/agent-*.jsonl` by `toolUseId` alone, while a workflow's agents are written under `<session>/subagents/workflows/wf_<id>/agent-*.jsonl` with no `toolUseId`, the run's `wf_` id named in the parent transcript. Count them by that id, so `Sdlc-Spike`'s seed keys hold what a spike with ultracode spent.
See .sdlc/work/698-workflow-tool-weighed/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-42] [idea] Paid comparison of a review round by factory.py agent against one started from a workflow

Left undone by 698-workflow-tool-weighed, carried forward when it landed: [idea] Run the paid comparison in `evaluation.md`'s *Cost*: one review round by `factory.py agent` beside the same reviewers started from one workflow at the change's worktree, replies held to a shape with a verdict field, comparing tokens per agent and whether each reply held its verdict without a mend. It settles whether a shaped reply is worth having for the factory's own `claude -p` call.
See .sdlc/work/698-workflow-tool-weighed/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-43] [idea] Flaky timing in test_a_hand_gate_gives_up_after_its_wait_and_records_nothing (it doesn't start with `pre-existing:`, so it can't be filed as a bug)

Left undone by 698-workflow-tool-weighed, carried forward when it landed: [bug] `tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing` failed on the remote gate of 2026-12-30 (run 52745261164: `assert 'up to 0.5 seconds' in ''`) on this change's prose-only diff, and passed here by name: a timing flake on a slower runner.
See .sdlc/work/698-workflow-tool-weighed/notes.md in its commit.
Raised 2026-12-30.
