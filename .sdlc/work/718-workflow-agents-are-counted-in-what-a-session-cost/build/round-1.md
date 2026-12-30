Workflow agents are now counted, both in what a spike cost and on a change's `Close` commit. The full gate passed on the finished code.

## Slices built

**One helper, `_agent_transcripts()`**, in `scripts/metrics.py`. Given a session's folder and the entries being counted, it returns the agent transcripts those entries started, each once:
- **Sub-agents:** each `subagents/agent-*.jsonl` whose `.meta.json` `toolUseId` names a call in those entries, as before.
- **Workflow agents:** each `subagents/workflows/<runId>/agent-*.jsonl`. The `runId` comes from a launch result (`toolUseResult.runId`) that answers a `Workflow` call in those entries. Only an id shaped `wf_` then letters, digits and hyphens is used.
- **Resumed runs:** the run ids are held in a set, so a run launched twice under one id is read once.

**The three places that looked for sub-agents now use it:** `branch_figures()`, and `read_events()` for both the person's session and a factory agent's. They pass the same entries they already counted, so the rule for which entries belong to a spike or change is unchanged.

`_subagent()` now returns only its events, since its caller no longer needs the parent id. It also returns nothing when `.meta.json` isn't a dict. A `toolUseId` that isn't a string never matches. The old loop in `read_events` worked the same way; `branch_figures` used to compare `str(...)`, which would only differ for a non-string id.

**Docs:**
- The factory README's "misses a workflow's agents for now" sentence now says they are counted.
- `docs/REFERENCE.md`, next to the spike's figures: workflow agents are included, and `seed_agent=` sums each agent's own span, so agents that ran side by side add up to more than the clock time.
- `docs/REFERENCE.md`, where change cost is described: workflow agents count as runs of their own type.
- The docstrings of `branch_figures()` and the module say where both kinds of agent are found.

## Tests added (`tests/test_metrics.py`)

- `test_branch_figures_count_the_agents_of_a_workflow_launched_on_the_branch`: a spike's workflow agents add their tokens and minutes. A launch on the base branch and one before the window add nothing.
- `test_a_workflow_launched_twice_under_one_id_is_counted_once`.
- `test_a_launch_that_names_no_readable_run_leaves_the_figures_as_they_were`, six cases: no `runId`, an integer, `wf_`, `../wf_spike-1`, a deeper path through `..`, and a missing folder. The figures stay exactly `SPIKE_FIGURES`.
- `test_a_change_s_events_hold_its_workflow_agents_under_their_own_types`: in both the person's session and a factory agent's, workflow agents show up as `workflow-subagent` and `sdlc:reviewer` runs. One launched on another change's branch is left out.

No existing expected figure was edited.

## Proving each test can fail

Each break was made with Edit and put back with Edit:
- **Runs never collected** (`runs.add(run)` replaced by `pass`): the branch-figures test went red with `(8, 35) == (15, 46)`, and the change-events test with `[] == [...]`.
- **Once-only read** (the run set made a list): the twice-launched test went red (`57 == 46`) while the single-launch test stayed green.
- **Id shape check** (`WORKFLOW_RUN_RE.fullmatch` removed): the `../wf_spike-1` case went red on `agent`, `out` and the cache counts. The deeper-path case still passed with the check removed, because its middle folder doesn't exist, so the `../` case is the one that proves the rule.
- **Spike window** (`branch_figures` given every entry instead of the counted ones): the branch-figures test went red, `(35, 126) == (15, 46)`.
- **Factory session's caller** (given no entries): the change-events test went red, `[] == [...]`.
- **Person session's caller** (given every entry instead of the change's): the change-events test went red, with the other change's `('workflow-subagent', 420000, 40)` included.
- **Every figure for a session with no workflow stays the same:** the existing `test_metrics.py` tests pass unedited.

There is no `plan.md` and no `notes.md`.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_metrics.py -k "workflow or names_no_readable"` before the code: the three positive tests failed on their assertions, and the six guard cases passed, as expected before any code existed.
- `uv run --group dev pytest -q tests/test_metrics.py` after the code: 302 passed. After each restore I ran the named test green again, then the module again: 302 passed.
- `uv run --group dev ruff check` and `ruff format --check` on `scripts/metrics.py` and `tests/test_metrics.py`: clean.
- **Real transcripts:** a read-only run of `_agent_transcripts()` over this repo's sessions on this machine found 39 runs and all 277 workflow agents. The other 2 of the 41 run folders hold only a `journal.jsonl` and no agents.
- **Restated lists:** `git grep -n -i "misses a workflow\|subagents/workflows\|sub-agents they started\|sub-agents a counted"` and `git grep -n -i workflow -- plugins/factory/skills skills` found no other place that restates what is counted.
- **Full gate:** `factory.py check 718` ended with `✔ Validation passed`. Rerun unchanged, it said `this code already passed an earlier check (2026-12-30T15:00:56Z) … nothing ran`.
