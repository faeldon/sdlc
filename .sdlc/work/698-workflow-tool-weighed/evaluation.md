# Evaluation: Claude Code's `Workflow` tool against the factory's loop and its spike

> Read on 2026-12-30, Claude Code 2.1.352. The tool's facts are the intent's *Approach*, read from
> its reference in a session that offered it on 2026-12-30; this build's session runs with
> workflows off, so it could not read the reference again. The snapshot
> `.sdlc/reports/harness-2026-12-27.json` lists `Workflow` among a session's tools. No workflow
> was started and nothing paid was run. What neither the reference nor a record shows is written
> as unknown.

## What was read

- **The tool, as the intent's *Approach* records it.** A script in plain JavaScript with no file or
  shell access, only its agents having tools; an agent started by its plugin type, on a named model
  and effort, its reply held to a JSON shape; agents in the session's working folder or a fresh
  worktree each, with no way named to put one in a worktree that already exists; the run in the
  background of the session that started it, a stopped run resumed only in that session, from the
  calls that had finished; no call that asks the person anything; at most 16 agents at once and
  1,000 over a run; started on the person's opt-in or a skill that says to, and a setting turns it
  off.
- **The tool's records on this machine.** This repo's session transcripts (the main checkout's
  project folder): a workflow's agents are written under
  `<session>/subagents/workflows/wf_<id>/agent-*.jsonl`, each `.meta.json` with `agentType:
  workflow-subagent`, `inWorkflowRun: true` and its `workflowPhase`, and **no** `toolUseId`. In
  three sessions read, 36 workflow calls and 251 agent metas, no meta named a `Workflow` call's id.
  The parent transcript names the run's `wf_` id (4 times, in the one session searched). The
  intent's own count, 33 runs, 234 agents, a median of 22,764 output tokens an agent, is its
  reading, not repeated here.
- **The factory.** `cmd_verdicts()` and the steps it names, `cmd_agent()`, `holds()`,
  `vouched()` and `_vouch()`, `child_env()` (`NO_WORKFLOWS_ENV`), `agent_hold()` and
  `scripts/machine_pool.py`, `record_cost()`, `run_records.AGENT_TIMEOUT`, the build skill's loop
  (`skills/build/SKILL.md`: every `agent` call with `run_in_background`, the reviewers in `missing`
  started "in one message, so they run in parallel", each pending decision asked with
  `AskUserQuestion`); then `cmd_spike()`, `_spike_begin()`, `_spike_refusals()`, `_spike_end()`,
  `cmd_seed()`'s spike offer, `skills/spike/SKILL.md`, and `sdlc.py branch-figures`
  (`metrics.branch_figures()`).

## The factory's loop, part by part

| Part | How the factory does it | What the tool gives | Covers? | What moving it would lose |
|---|---|---|---|---|
| Who decides the next step | `cmd_verdicts()` reads the change's files (reports, reviews, `decisions.md`, the gate's record) and names one step; the supervisor's session runs it and reads again | the script decides, in JavaScript, from the replies it holds | **partly**: a script can sequence agents, but it reads no file, so it can't read the gate's record, `decisions.md` or `HEAD`, which `verdicts` steps on | a next step decided from the change's state on disk, so any session reading it decides the same; the stop when `HEAD` moved |
| The review round's parallel agents | the supervisor starts each reviewer in `missing` as its own `factory.py agent … --task review --role <r>` in one message, each a `claude -p` | parallel agents of a plugin type, on a model and effort, a reply held to a JSON shape | **partly** (weighed below) | the per-agent guards below: the filed record, the slot, the cost row, the role's session to mend |
| The reply filed as a record | `cmd_agent()` picks the reply that `holds()` the role's answer, scrubs it, writes it, and `_vouch()` records its hash; a reply is a verdict only while `vouched()` | the reply returned to the script, which can't write a file | **no**: something outside the script must write it, and a reply an agent wrote is what `vouched()` exists to refuse | the rule that only the script files a verdict |
| The worktree | every role runs with its `cwd` at the change's one worktree, kept across rounds and roles | the session's working folder, or a fresh worktree each; none named for one that exists | **no**: the supervisor's session works from the main checkout for many changes at once, and a fresh worktree would split the change's tree | the change's one tree and its uncommitted state between rounds |
| The person's questions | `verdicts` says `decide`; the supervisor asks with `AskUserQuestion`, `decisions` files the answer, and the loop reads it | no call that asks the person | **no**: a workflow must end before the question and start again after | a run that waits on the person mid-loop and goes on from their answer |
| Resuming after the session ends | the state is the change's files; any later `/sdlc-factory:build` reads `verdicts` and goes on; a role's session resumes by its id in `runs/<agent>.sessions` | a stopped run resumes only in the session that started it, from its finished calls | **no** | a run that outlives its supervisor's session, and a builder resumed with its context across rounds |
| The machine's slots | `agent_hold()` takes an agent's weight from the pool (`machine_pool.py`), shared with every gate and every other build on the machine | at most 16 agents at once in one workflow | **no**: a bound per workflow, not across builds and gates | the bound on load that lets several builds share one machine |
| The cost record | `record_cost()` writes each session's tokens, dollars, turns and minutes to `runs/costs.jsonl`, from its stream | each agent's transcript, under `subagents/workflows/wf_<id>/` | **partly**: tokens per agent are on disk; dollars per agent, and a link from an agent to the call that started it, are not (no `toolUseId`) | the per-role figures close's `measure`, `run_cost()` and the retrospective read |
| Workflows inside the factory's agents | `child_env()` sets `CLAUDE_CODE_DISABLE_WORKFLOWS=1` for every session | the setting that turns the tool off | **yes**: the built-in's own switch is the one used | nothing; this stays as it is |

### The review round, on its own

It is the part nearest to what the tool does: a known set of agents of known types, run at once,
each reply held to a shape. The tool would give two things the factory builds by hand: one call
starting them all, where the supervisor's skill says to start them in one message, and a reply
held to a JSON shape, where the factory reads verdict lines and mends a reply that holds none
(`holds()`, `preamble()`, `mend`). Against that, each reviewer today is a guarded step: it holds
a slot of the machine's pool, writes its own cost row, has its reply scrubbed and vouched by the
script, and keeps a session id a `mend` or `reask` resumes or replaces. Inside a workflow, the
script could do none of these, since it reads and writes no file, and the session around it would
have to file every reply after the run, putting a model between the reply and the record. The
16-agent cap is no constraint here: a round has at most seven reviewers. So the shape is the gain,
and it isn't the tool's alone to give: whether `claude -p` can hold a reply to a JSON shape for
`factory.py agent` was not read here, and is **unknown**.

## The spike

`/sdlc-factory:spike` already lets its session use workflows: the skill says the person may start
it with `claude --effort ultracode`, and nothing in the plugin turns it on or off there. So the
question is what the spike does that a workflow doesn't:

| Part | How the spike does it | What the tool gives | Covers? |
|---|---|---|---|
| The checkout | `_spike_begin()` makes `.claude/worktrees/spike-<id>` on `sdlc-spike/<id>` at the base branch's tip, named so no change reader takes it; the session moves in with `EnterWorktree` | a fresh worktree per agent, not one for the session's whole trial | **no**: per agent, and with names no reader knows to skip |
| The suite, in the pool | `spike <id> --check` runs the base branch's `check` holding a gate's weight | agents with shell tools run what they run, outside the pool | **no** |
| The findings, behind one question | `--question` shows the `## From a spike` section; `--end` appends it to the seed's filed notes only after the yes, refused if it changed since it was shown | no call that asks the person, no file written by the script | **no** |
| The recorded cost | `--end` runs `sdlc.py branch-figures`, which `open-seed` carries to the change and close reports as `Sdlc-Spike` | each agent's transcript | **partly**, and **missed today**: `branch_figures()` reads `<session>/subagents/agent-*.jsonl` by `toolUseId` alone, and a workflow's agents are under `subagents/workflows/wf_<id>/` with none, so a spike that ran a workflow records none of its agents' tokens |
| The cleanup | `--end` removes the checkout and branch, kept only when the branch holds a commit | a fresh worktree's own cleanup, for the agents' worktrees | **no**: the spike's checkout is the session's, not an agent's |

No spike runs while the register is on GitHub issues: `_spike_refusals()` refuses `--begin` there,
since a seed's notes live on its issue, and `cmd_seed()` turns a seed's open spike marks into a
warning, the build going on without the spike. This repo's register is on issues
(`.sdlc/config.toml`, `[register] backend = "issues"`), so here a person has only what any session
has: a session of their own, with workflows if they start it so, and its findings written to the
seed's issue by hand or carried into the change's intent.

## Cost

Past workflow runs and past factory runs are not the same work, so no figure here compares them.
The factory's own cost per role is recorded per session in `runs/costs.jsonl` (624's evaluation
gives its medians). A workflow's agents each leave a transcript with their tokens; their dollars,
and how a review round run as a workflow would compare with the same round run by
`factory.py agent`, are **unmeasured**. Settling it needs paid runs on both sides, on the same
build, which is **the person's to run**, not an agent's: one review round of a change run by the
factory (`factory.py agent <id> --task review --role <r>` for each reviewer), beside the same
reviewers started from one workflow in a session at that change's worktree, their replies held to
a shape with a verdict field, comparing each agent's transcript tokens with the factory's
`runs/costs.jsonl` rows, and whether each reply would have held its verdict without a mend.

The spike's cost record is an undercount whenever its session ran a workflow (*The spike*, above):
a gap in what is recorded, not a cost of either side.

## Behaviour

The tool fits what the factory's agents rely on in one place, a reply held to a shape, and misses
the rest. Its script reads and writes no file, so it can't decide a step from the change's state,
file a reply as a vouched record, or see `HEAD` move. It can't ask the person, so a run that
meets a blocking decision has to end and start again. Its agents work in the session's folder or a
fresh worktree, never the change's existing one. It resumes only in the session that started it,
where the factory's state outlives any session. Its bound is per workflow, where the factory's
pool bounds every build and gate on the machine. The guards around each agent (the ledger, the
`HEAD` stop, the slots, the watched files, the child environment) would stay the factory's either
way, and would need a step per agent the tool doesn't offer.

For the spike, the tool fits as it is used now: inside the session, at the person's choice. The
spike's own parts (the checkout, the pool, the one question, the recorded cost, the cleanup) are
around the session, not inside it, and the tool offers none of them.

## Availability

The tool needs the person's opt-in or a skill that says to call it, and a setting turns it off;
the snapshot of 2026-12-27 shows it in a session's tools on 2.1.352. Which plans and providers
offer it, and the earliest version that carries it, are **unknown**: the reference doesn't say,
and there is one snapshot. The factory's agents would need it on in their sessions, where
`child_env()` turns it off on purpose; the supervisor's session would need the person's opt-in on
every run. The factory's own loop runs wherever `claude -p` with `stream-json` does.

## Verdict: the factory's loop

**Keep.** The factory's loop stays a script of its own, deciding each step from the change's
files and starting each agent as a `claude -p` of its own. A workflow could start the review
round's agents at once and hold their replies to a shape, but its script reads and writes no file,
can't ask the person, resumes only in its own session and bounds only itself, which is where the
factory's loop does its work: the step decided from disk, the reply vouched by the script, the
question to the person, the run outliving its session, the machine's pool. A wrap would put the
tool under the same guards while losing the files they read. Nothing is swapped here.

## Verdict: the spike

**Keep.** The spike keeps its checkout, its check in the pool, its one question, its recorded cost
and its cleanup, and keeps letting its session use workflows at the person's choice: the tool is
already used inside it, and does none of what the spike adds around it. The one gap is the spike's
own: its recorded cost misses a workflow's agents, proposed as a seed in `notes.md`.

Markers set in `docs/FEATURES.md`, each `keep`: `tool:Workflow` on the `factory` entry and on the
`/sdlc-factory:spike` entry.
