"""What a change cost, from this repo's Claude Code session transcripts: its timeline, read once at
close and written as `Sdlc-*` trailers on the `Close` commit, where history keeps it.

Loaded by path from `sdlc.py`, like the trackers: `uv run --script` and the tests put different
directories on sys.path. Pure functions only, and no import of `sdlc.py`.

The contract the follow-ups extend, never redefine:

    read_events(dirs, branch, ident, check_cmd, roles=None, models=None) -> [event]   numbers
    summarize(events, dep_closes, cfg, way, tier) -> summary   stages, clocks, stops, tokens
    trailers(summary)                             -> [line]    `Sdlc-Key: name k=v k=v`
    parse_trailers(body)                          -> dict | None

Rework within a change, read from the same events and summary, written on lines of its own:

    rework(events, summary, factory, final, tier) -> dict      `Sdlc-Rework`, `Sdlc-Review`
    happy(events, summary, factory, tier, done)   -> dict      `Sdlc-Happy`
    spike(events, summary, seeded=None)           -> dict | None   `Sdlc-Spike`
    in_change_trailers(done, first_time, spiked)  -> [line]

A spike on a seed, before any change exists (584), is costed at its end from the transcripts on its
own branch, and its rows reach the change that builds the seed:

    branch_figures(dirs, branch, since)           -> dict | None   one spike's figures

`Sdlc-Spike` then carries, after the change's own keys, `seed=<rows> seed_kept=<rows kept>` and,
summed over the rows with figures, `seed_elapsed`, `seed_agent` (minutes), `seed_in`,
`seed_cache_create`, `seed_cache_read` and `seed_out`, each left out, never 0, when no row has
figures. A change with no rows gets exactly the line, or none, it got before.

`Sdlc-Rework`'s `spec_edits` and `spec_lines` count only the edits to `spec.md` after design that
the transcripts show: the person's session, never a spec a factory agent or a landing fixed. Where
a Tier 2 spec failed is a line of its own, from git alone:

    requirements(text)                            -> {id: text}   a spec's `## Requirements`
    spec_line(spec, counts, tier, plan)           -> line | None  `Sdlc-Spec`

`Sdlc-Spec: requirements=<n> model=<m> revisions=<n> drift=<lines> drift_reqs=<n>
drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n> restarts=<n>
restarts_cited=<n> plan=<0|1>`, read back as `spec`, from the landed `spec.md` and
`run_records.spec_counts()`: `model` is the spec-writer's (`unknown` with none recorded,
`hand` for a spec written by hand, which has `requirements` and `model` alone, the run's own
fields when the factory built it, and drift when its intent's `spec_hash:` names the blob
`sdlc.py mark-spec` recorded at its yes, built by the factory or not), drift is the
approved draft against the landed spec, and a decision cites a requirement when its reasons or
its reconsider section name one of the spec's ids as a whole word. Every field but the first two
is left out when it can't be known, never 0. Close writes it on a Tier 2 change's `Close` commit,
never a dropped one's; a failure leaves it out and `Sdlc-Coverage` gains ` spec=failed`. A `Close`
commit without it was closed before it was recorded: the retrospective works it out from history.
`plan` (597) is whether the change landed with a written `plan.md`, 1 or 0, left out of a line
written before it was recorded, which reads as unrecorded, never 0.

On a factory change, `Sdlc-Rework` counts its ledger: `blocking=`, `defaults=` (every default
line), `defaults_open=` (those still unticked) and `defaults_settled=` (those the approver
settled, never the person's word; absent from a change closed before it was counted, never 0).

An event is a dict with `ts` (an aware datetime) and `kind`:

    skill{name}  turn{ms}  human{reply, command, plugin, asked, interrupt, words, started?}  harness
    tokens{in, cache_create, cache_read, out}
    edit{artifact, added, removed, role?}  stage{to}  plan{action}  question  answer{reply, waited}
    check{ok}  permission{name, rejected}  mode{modes}  tool{name, error, role?}
    subagent{role, ms, in, cache_create, cache_read, out, behaviour, calls, model?}
    runtime{claude?, model?}  step{name, stage, skill}

A `step` is a shell call in the person's session (never a factory role's) that runs `sdlc.py new`,
`mark-spec`, `ship` or `close` (`STEP_RUN_RE`), with the stage it belongs to and `skill` the plugin
skill the person last started (`_started_skill()`: a typed or text slash command, or one the Skill
tool started; any other slash command ends it), None with none. `summarize()` ignores it.
`by_hand(events)` names, in `STAGES` order, each stage a step ran under no skill that runs it
(`BY_HAND_OPENERS`), written as `Sdlc-ByHand: stages=<s>,<s>` (`stages=none` with none) whenever
the transcripts were read, and read back as `by_hand`, a list; a `Close` commit without it was
closed before it was counted, or measured from history alone: unrecorded, never none (428).

A `human` event's `words` is how many whitespace-separated words the person typed (`_words()`): a
slash command's name and arguments, a reply's text, never what the harness wraps around it. It is
summed per stage and written as `words=` on `Sdlc-Stage` and `Sdlc-Totals`.

A `tool` is one tool call, any tool: named as a prompt is (`_prompt_name()`), with `error` its
result's `is_error`, None when it had no result (an interrupted turn). A sub-agent's calls and a
factory agent's session's carry its `role`, as its edits do. They are written one `Sdlc-Tool` line
a name, `Sdlc-Tool: <name> calls=<n> errors=<n> <stage>=<n> …`, with `tools=` (all calls) on
`Sdlc-Totals`. A `Close` commit without `tools=` or `words=` was closed before they were counted,
or measured from history alone: unrecorded, never none.

How an agent worked is counted in the same pass over its run's entries (`_run()`, `_behaviour()`),
never a second: a `subagent` event's `behaviour` holds `BEHAVIOURS` as counts and `calls` its tool
calls by `_prompt_name()`, both None when counting raised. `edits=` is its `EDIT_TOOLS` calls,
`shell_edits=` its shell commands (`SHELL_TOOLS`: `Bash`, or `PowerShell`, 330) that write a file
by a named shape (`_shell()`), `bg=` those that went to the background (a result's
`toolUseResult.backgroundTaskId`, or a lone `&` anywhere outside quotes and heredoc bodies; before
168, only one ending the whole command),
`tool_errors=` its results with `is_error`, `test_runs=` its runs of the host's check, the hand
gate, the factory's `check` or a `TEST_RUNNERS` program, and `broke=` the test runs whose output
matches `BROKE_RE` with an edit since the run before. `read_events(models=)` maps a factory
session's id to the model `runs/costs.jsonl` records for it, the event's `model`; a sub-agent's run
has none. Each is written at the end of the role's `Sdlc-Role` line: `model=` (sorted, `,`-joined,
each `_model_word()`, left off with none known), then the six counts; and one `Sdlc-Calls: <role>
<name>=<n> …` line a role, read back as `calls`. A role whose counting failed keeps none of them,
and `Sdlc-Coverage` gains ` behaviour=failed`. A role line without `edits=` was closed before they
were counted, or its counting failed: unrecorded, never zero. Every count is a lower bound: a shape
not named is missed.

A `question` is an `AskUserQuestion` call and its `answer` what the person chose, as a class like
a typed reply, with the seconds the dialog waited: theirs, never the agent's. Every gate asks in a
dialog, so inside a gated skill's span a dialog is a candidate for the gate, picked by the same
rule as a typed reply; one not picked, or never answered (dismissed, timed out, refused), stays a
`question`.

A `permission` is a tool prompt the person answered (`_prompts()`): never their own questions or
plan gates, which are `question` and `plan`, and never a `config` decision. Its `name` is the
tool, and for a shell the program, led by the shell's name, from `_prompt_name()`:
`Bash:git:push`, `PowerShell:git:push`. It is written as an `Sdlc-Prompt` line and `prompts=`; a
`Close` commit from before that carries `permission=`, which counted questions and plan
approvals, and is never read as prompts.

`edit.role` is set on an edit a sub-agent made, and absent on the session's own. `artifact()` is
the classifier, public so a reader of the change's diff names its files the same way. A session
the factory ran as one of its agents (`roles`) is a `subagent` run like a sub-agent's, and its own
sub-agents (the builder's read-only explorers) are runs of their own types. A sub-agent belongs to
the counted entries by the call that started it, and a workflow's agents by the `Workflow` call
whose result names their run (`_agent_transcripts()`), each a run of its own type,
`workflow-subagent` unless the workflow named another.

The factory's supervisor carries several changes from one session in the main checkout: a change
keeps of it only the `/sdlc-factory:build` naming it and the dialogs whose question names its
`NNN-slug` (`_supervised()`), so its span holds its own gate and decisions alone.

No message text, file path or session id leaves `read_events`: a reply is a class (approve,
fix, revise, other), an edit an artifact kind, a check pass or fail. `fix` is asking for the
review's own findings to be fixed (`FIX_RE`), never counted as a revise.

An entry the harness sent, a background task's notice (`origin.kind: task-notification`) or a
compaction summary (`isCompactSummary`), is a `harness` event, never the person: no stop, no wait.
A slash command is a `command`, never a stop; `plugin` when it is one of the plugins' skills, which
alone open stages. One that isn't a plugin's skill and that no agent output follows (`started`
when one does) leaves the person's wait open, so the reply after it is read as if it weren't there
(742); its output, a `<local-command-stdout>` or `<local-command-stderr>` entry, makes no event.
Each other typed entry is an `extra` stop, given a kind when its span closes (`EXTRA_KINDS`):
`after_gate` once the gated skill's WAIT is answered, `revise` before it, `fix` for asking the
review's findings fixed before it, `asked` when the agent's last text ended with a
question, its offered answers after it or not (`_ends_with_question()`), `interrupt` for an
interrupted turn, and `unprompted` for the rest; a line from before `fix` reads it as 0. They are
written as `Sdlc-Extra` lines, with `harness=` and `command=` on `Sdlc-Totals`: a `Close` commit
without those counted harness entries and other commands as `extra`, and is read as
unclassified, never as none. Each gated skill with an `after_gate` stop gets its own line,
`Sdlc-AfterGate: <skill> stops=<n>`, read back as `after_gate: {skill: {"stops": n}}`: a `Close`
commit without one names no skill for its `after_gate` stops, never 0 of them.

Each plugin skill a change's events started, typed or through the Skill tool, is one `Sdlc-Skill:
<skill> runs=<n>` line, after the `Sdlc-Tool` lines, read back as `skills: {skill: {"runs": n}}`:
the retrospective's count of a skill's use. A `Close` commit without any was closed before skills
were counted: unrecorded, never a skill unused.

Lead time, from the change's `opened:` to its close, and where it went, on a line of its own:

    lead_time(opened, closed, first, ready, landing, intervals) -> dict   seconds by part
    ready_split(ready, end, timed, slot, gate=0)  -> dict      `ready_wait`'s seconds by cause
    idle_split(first, ready, intervals, timed, gate, slot, stall_after=None, busy=())
                                                  -> dict   `idle`'s seconds by cause
    lead_trailer(lead, source, split=None, idle=None) -> line  `Sdlc-Lead`

`Sdlc-Lead: lead=<m> queued=<m> agents=<m> idle=<m> ready_wait=<m> landing=<m> source=<word>`, in
whole minutes, read back as `lead`: `queued` from opened to the first agent or edit, `agents` the
union of the agents' runs from then to ready (parallel reviewers count once), `idle` the rest of
that span, `ready_wait` from ready to the landing (to the close with no landing) and `landing` from
the landing to the close. A part that can't be known is left out, never 0; `source` is `runs`
(the factory's run files), `transcripts` or `git`. A change with no `opened:` has no line, and
`Sdlc-Coverage` says so (` lead=none`, ` lead=bad-opened`, ` lead=failed`): a `Close` commit
without it is unmeasured, never a lead of 0.

A factory change with a ready mark and events also splits `ready_wait` by cause (308,
`READY_CAUSES`), as fields right after it: `wait_checks` (its acceptance checks run before
ready, `factory.py precheck`), `wait_asked` (a dialog naming the change), `wait_train` (a train
under way), `wait_pool` and `wait_memory` (a factory step waiting for the machine's slots, or for
memory, from its `runs/machine-waits.jsonl`, from 359), `wait_gate` (the hand gate running, its
`Seconds:`, from 343), `wait_slot` (the hand gate's slot wait), `wait_depends` (a `depends_on:`
change not yet closed, to its `Close` commit, from 518) and `wait_handed` (since the latest
handback row in its `runs/ready-waits.jsonl`, `factory.py stage <NNN> test`, with no landing
started, from 518; left out with no such row), each of the two claiming only what the causes
before them leave (`READY_LATE`), and `wait_rest`, the minutes the others leave, so they add up to
`ready_wait`. Close writes all of them or none: a `Close` commit without them is unsplit, never a
wait of 0. One from before 343 carries the five but `wait_gate`, one from before 359 none of
`wait_pool` and `wait_memory`, and one from before 518 neither `wait_depends` nor `wait_handed`,
and each is still split; a later cause's share is read only from the lines that carry it.

A factory change whose marks are its run files (`source=runs`), with events, also splits `idle`
by cause (343, `IDLE_CAUSES`), as fields right after `idle=`: `idle_decide` (a `decided`,
`direct` or `reask` run waiting on its answer, from the latest earlier run's end to its start),
`idle_asked` (a dialog naming the change), `idle_pool` and `idle_memory` (a step waiting for the
machine, from 359), `idle_gate` (the round gates' `Seconds:` up to the round that made it ready),
`idle_slot` (their `Waited:`, only while the branch has no `runs/machine-waits.jsonl`, whose rows
hold those waits), `idle_hold` (held on another change, `runs/held.md`'s `SINCE:` to its
`RELEASED:` or a plain hold's next run, from 692; left out with no readable `SINCE:`),
`idle_stall` (a gap between runs still longer than `run_records.STALL_MINUTES` once the causes
before it and the gates' and checks' runs are out, from 692; left out with no run times), each of
the two claiming only what the causes before them leave, and `idle_rest`, the minutes the others
leave, so they add up to `idle`. Close writes all of them or none; a `Close` commit without them is
unsplit, never an idle of 0, one from before 359 carries the five but `idle_pool` and
`idle_memory`, and one from before 692 neither `idle_hold` nor `idle_stall`. When reading the
records for it fails, the line is written without them and `Sdlc-Coverage` gains
`idle_split=failed`. Rounded cumulatively, each field the minutes its running total adds.
`LEAD_PARTS` never holds a cause field, so the shares count `idle` and `ready_wait` once.

What a change ran on, on a line of its own:

    runtime_trailer(events, role_models, plugin)  -> line | None   `Sdlc-Runtime`

A `runtime` event is one Claude Code version (an entry's `version`) or one model (an assistant
entry's `message.model`, never the harness's `<synthetic>`) a run of the change carried: the main
session, a factory agent's session or a sub-agent's, one event a distinct value a run. It moves no
clock. `Sdlc-Runtime: claude=<v>[,<v>…] models=<m>[,<m>…] plugin=<v>` joins them with the factory
roles' models from `runs/costs.jsonl` and the plugin's version close passes in, each part sorted,
deduplicated and `_model_word()`, and a part not known left out, never empty; read back as
`runtime`, a dict of text. Close writes it on every `Close` and `Drop` commit, `plugin=` alone
from history; a failure leaves it out and `Sdlc-Coverage` gains ` runtime=failed`. A `Close`
commit without it was closed before it was recorded: unrecorded, never unchanged.

A change `/sdlc-factory:land` landed may say on its `Sdlc-Landed` how many paths changed after its
last review (`unreviewed=<n>`, or `unknown` with no snapshot to compare). `landed_unreviewed()`
carries it to `Sdlc-Totals` as `unreviewed=`, beside `auto=`; a change without it has none.
When the person gave the change an impact at the landing other than its approver's (275), the line
says so before any `unreviewed=`: `impact=<part>` the person's, `proposed=<part|unset>` the
approver's, read back as fields of `landed`. A landing without them shipped the approver's. A
part is `breaking`, `minor`, `patch` or `none`; a `major` is a line from before `breaking` (546),
returned here as written, which `sdlc.py`'s `closed_changes()` reads as it.

What made the landing ask (817) follows every field its commit writes, before `gate=`:
`signals=<kind>[,<kind>…]`, the signal kinds of the reading that decided the landing, each one of
`LANDED_SIGNALS` (the factory's `landing.SIGNAL_KINDS`, a copy pinned by a test), in that order;
`signals=none` when it raised none, always for `by=auto`; or `signals=unknown` when no reading was
kept, its body then saying why in fixed words. `landed_signals(landed)` reads it back, the kinds as
a list, `[]` for `none`, and None for `unknown`, a word outside the kinds or a line without the
field, every landing from before: unrecorded, never none. Only those words are ever written,
never a path, a decision's text or an issue's.

How the landing was gated (484) is the line's last field, `gate=<kind>`, written by `land --close`
and read back as `landed["gate"]`: `full`, `[commands] check` ran on the change's own stacked
commit; `reused`, its round gate passed on the tree that lands and nothing ran; `rest`, the base
branch's `land_rest` ran what its round check left out; `train`, an earlier gate at the train's tip,
on a later change's commit, covered it; `pr`, the change landed through a pull request whose checks
the base branch names in `[git] pr_checks` were its gate (708); `none`, the base branch names no
`[commands] check`. A reader names all six. A line without it, every landing from before, is
unknown, never a gate.

A change that landed through a pull request (527) says so on its `Close` commit, the last line of
it: `Sdlc-LandedVia: way=pr commits=<n>`, `n` the change's own commits, those before the `Close` on
the base's first-parent line, so a reader counts back past them rather than trust a sha GitHub
rewrote. That commit's author date is when the change was proposed, where its spans end, and its
committer date when it landed. A change landed directly where its base branch takes pull requests
(682) says `Sdlc-LandedVia: way=direct`, with nothing to count: its `Close` sits right on its
`Sdlc-Base:`. A line without it, every local close, landed here. Written by `land_change.py`, not a
function here, and read back as the dict `landedvia`.

`Sdlc-Landed: by=<who>` has three values, each kept apart from the others: `person`, whose yes
passed the batch's gate; `auto`, a batch with no risk signal that passed itself; and `autopilot`
(216), a change the factory's autopilot landed while the person was away, signals and all. A
reader that branches on the value names all three. An `autopilot` landing is counted as
`autopilot=1` in `Sdlc-Totals`, beside `auto=`, and its ship and close read `autopilot` in
`Sdlc-Happy`, which no first-time rate counts: neither is ever the person's. A change the
marshal added to a landing train under way (604) carries `joined=mid-train` right after `by=`, an
extension of the line: `by=` still takes only those three values, and such a landing is always
`by=auto`, counted as `auto=1` like any landing that passed itself.

What each kind of heavy factory step used of the machine, on lines of their own (360):

    use_trailers(by_step)                         -> [line]    `Sdlc-Use`, one per step

`by_step` is `run_records.use_by_step()` over the change's `runs/machine-use.jsonl`, the
rows `factory.py` writes as each step that held slots ends: its children's CPU and peak memory
from the operating system's accounting, `getrusage(RUSAGE_CHILDREN)`. `Sdlc-Use: <step> runs=<n>
wall=<s> cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, whole numbers, one line a step in
`USE_STEPS` order then any other by name, read back as `use: {step: {field: int}}`: `wall` and
`cpu` the steps' seconds summed, `share` the core-seconds they were given (`SDLC_CPUS` times
wall), `slots` the slot-seconds they held, and `peak_mb` the largest single process's peak, left
out when unknown, never 0. `cpu` is a lower bound: a process orphaned or left in the background
isn't counted. Steps are never summed into one another (a check inside an agent's session is in
both). Close writes them on a factory change's `Close` commit, never a dropped one's; a failure
leaves them out and `Sdlc-Coverage` gains ` use=failed`. A `Close` commit without any was closed
before use was recorded, or recorded none: unmeasured, never a use of 0.

The machine a change ran on goes on a line of its own (372):

    machine_trailer(facts)                        -> line|None `Sdlc-Machine`
    machine_class(cores, mem_gb, arch)            -> str       its class, 8 hex digits

`Sdlc-Machine: cores=<n> mem_gb=<n> arch=<word> class=<8 hex>`, read back as `machine: {cores:
int, mem_gb: int, arch: str, class: str}`, the class kept as the text it was written as. `cores`
is the machine's logical cores, `mem_gb` its whole GiB of physical memory, `arch` one word
(`arm64`, `x86_64`); the class is the first 8 hex digits of the SHA-256 of the cores, the memory
rounded to the nearest power of two, and the arch, so it says no more than the line does. Never
a host name, user, path or CPU model. A fact that couldn't be read is left out, never 0, and the
class is written only when all three were read. Close writes it on every `Close` commit of a
change that isn't dropped, built by the factory or by hand, last of the lines measuring writes,
from the machine close runs on: that machine stands for the change's, since every timed record
close reads counts only while this clone's ledger vouches for it (a clone moved between machines
mid-change, or on a disk two machines share, is the limit of that). A partial reading gives
`Sdlc-Coverage` ` machine=partial`, none read ` machine=none` and no line, and a failure
` machine=failed` and no line. A `Close` commit without it is machine unknown, never a class.

Where a change's finding came from goes on a line of its own, `Sdlc-Origin: <host|self>`, read
back as `origin`, its text. Close writes it on `Close` commits only, from the intent's `origin:`
line, and only for one of the two words. A `Close` commit without it was closed before origins
were recorded, or its intent named none: unknown, never `self`.

Read stops as upper bounds and token spans as lower: a harness entry of a shape not named above
still looks like something the person typed.
"""

from __future__ import annotations

import difflib
import hashlib
import json
import re
import shlex
import statistics
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

TOKEN_FIELDS = (
    "input_tokens",
    "cache_creation_input_tokens",
    "cache_read_input_tokens",
    "output_tokens",
)
# The short names the timeline and trailers use for them.
TOKEN_KEYS = dict(zip(TOKEN_FIELDS, ("in", "cache_create", "cache_read", "out"), strict=True))
# Either plugin's skills, for stage boundaries: `sdlc:spec`, `sdlc-factory:build`.
PLUGIN_SKILL = r"sdlc(?:-factory)?:[a-z0-9-]+"
SKILL_RE = re.compile(rf"<command-name>/({PLUGIN_SKILL})</command-name>")
# The same, as the Skill tool names one the session starts itself.
SKILL_NAME_RE = re.compile(rf"^{PLUGIN_SKILL}$")
ARGS_RE = re.compile(r"<command-args>(.*?)</command-args>", re.S)
STAGE_LINE_RE = re.compile(r"^stage:\s*([a-z]+)\s*$", re.M)
# A run of the gate by hand, `sdlc.py gate NNN`, wherever the plugin is installed: a `check`. A
# quoted path ends in a quote, as `FACTORY_CHECK_RE` allows.
HAND_GATE_RE = re.compile(r"scripts/sdlc\.py['\"]?\s+gate(?:\s|$)")
# An agent's full run through the factory's `check NNN`, the same command in a gate slot: a
# `check` too. Never its `land-check` or `gate`, which the script runs itself. A quoted path ends
# in a quote, as `HAND_GATE_RE` allows.
FACTORY_CHECK_RE = re.compile(r"scripts/factory\.py['\"]?\s+check(?:\s|$)")
# A change's branch: its number and slug (`sdlc.py`'s `DIR_RE`).
DIR_RE = re.compile(r"^\d{3,}-[a-z0-9][a-z0-9-]*$")
APPROVE_RE = re.compile(
    r"^\s*(yes|y|yep|yeah|ok|okay|go|go ahead|approve|approved|lgtm|ship it|do it|correct|"
    r"sure|proceed)\b",
    re.I,
)
REVISE_RE = re.compile(r"\b(revise|edit|change|fix|rethink|no|not yet|instead|rather)\b", re.I)
# Asking for the review's own findings to be fixed, as ship's question offers ("fix all 5 first",
# "fix F1"): the review working, not the change reworked, so it is never a `revise`.
FIX_RE = re.compile(r"^\s*fix\s+(all\b|F\d)", re.I)
EDIT_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
# The shell tools a session may be given (330): `Bash`, or `PowerShell` where it is the primary
# shell on Windows. Each is read by the same rules, and named by its own tool.
SHELL_TOOLS = ("Bash", "PowerShell")
# Why an extra stop happened, read from its shape alone (`summarize()`).
EXTRA_KINDS = ("after_gate", "revise", "asked", "unprompted", "interrupt", "fix")
# What Claude Code records before a typed command's `<command-name>`; only at the text's start.
MESSAGE_RE = re.compile(r"^\s*<command-message>[^<]*</command-message>\s*")
# A typed slash command, its `<command-message>` block first or not (410 R9): the block's pattern is
# `MESSAGE_RE`'s, so both readers take the same shape.
COMMAND_RE = re.compile(r"^\s*(?:<command-message>[^<]*</command-message>\s*)?<command-name>/")
# A slash command the person sent as text, which the session then starts itself: a plugin's
# `/<plugin>:<skill>` alone, so a reply opening with a path (`/tmp is ...`) is a reply.
TEXT_COMMAND_RE = re.compile(r"^\s*/([A-Za-z0-9_-]+:[A-Za-z0-9_-]+)(?:\s|$)")
# A run of a step that opens a change, approves a spec, lands it or closes it (428), wherever the
# plugin is installed, as `HAND_GATE_RE` allows: a `step` event, and the stage it belongs to.
STEP_RUN_RE = re.compile(r"scripts/sdlc\.py['\"]?\s+(new|mark-spec|ship|close)(?=\s|$)")
STEP_STAGES = {"new": "intent", "mark-spec": "design", "ship": "ship", "close": "close"}
# The skills that run each stage's step as their own: a `step` under any other skill, or none, is
# that stage run by hand (`by_hand()`). `/sdlc:drop` runs `close` to record a drop.
# `sdlc-factory:spec` here, in `SKILL_STAGE`, `GATES` and `SPEC_SKILLS` is a retired skill (517):
# its name is read from past transcripts, and kept for good, never a shim to remove.
BY_HAND_OPENERS = {
    "intent": ("sdlc:intent",),
    "design": ("sdlc:spec", "sdlc-factory:spec"),
    "ship": ("sdlc:ship", "sdlc-factory:land"),
    "close": ("sdlc:close", "sdlc:drop", "sdlc-factory:land"),
}
INTERRUPT_RE = re.compile(r"^\s*\[Request interrupted by user")
# What Claude Code records beside a typed command that starts no turn: the command's output (742).
COMMAND_OUTPUT_RE = re.compile(r"^\s*<local-command-(?:stdout|stderr)>")

STAGES = ("intent", "spike", "design", "build", "test", "ship", "close")
# What opens a stage: a skill, or the `stage:` an intent is edited to.
SKILL_STAGE = {
    "sdlc:intent": "intent",
    "sdlc:spec": "design",
    "sdlc-factory:spec": "design",
    "sdlc-factory:build": "build",
    "sdlc:ship": "ship",
    "sdlc:close": "close",
    # The factory's landing ships and closes a batch behind one gate: its stage is ship's.
    "sdlc-factory:land": "ship",
}
STAGE_EDIT = {
    "plan": "intent",
    "spike": "spike",
    "design": "design",
    "build": "build",
    "test": "test",
    "ship": "ship",
    "shipped": "ship",
}
# Where each gated skill's WAIT falls among its stops: last, after an interview or a draft, or
# first_approval, for the factory's build, whose yes comes before an unattended run: a revise of
# the spec draft shown before it is a question, never the gate.
GATES = {
    "sdlc:intent": "last",
    "sdlc:spec": "last",
    "sdlc:ship": "last",
    "sdlc:close": "last",
    "sdlc-factory:spec": "last",
    "sdlc-factory:build": "first_approval",
    "sdlc-factory:land": "first_approval",
}
# The gates each way of running requires, so a change's stops can be read against them. A factory
# Tier 2 that ran a spec stage of its own owes `spec` too (`summarize()`); one whose spec the
# supervisor drafted before its gate doesn't.
REQUIRED = {
    ("manual", 2): ("intent", "spec", "plan", "ship", "close"),
    ("manual", 1): ("intent", "ship", "close"),
    ("factory", 1): ("intent", "run", "ship", "close"),
    ("factory", 2): ("intent", "run", "ship", "close"),
}


# ---------------------------------------------------------------- the transcripts


def _project_dirs(main: Path) -> list[Path]:
    """Claude Code's transcript folders for this repo: the main checkout's and its change
    worktrees', exactly. A folder name is the checkout's path with every other character a `-`, so
    a sibling repo whose name only starts with this one's is never matched."""
    base = Path.home() / ".claude" / "projects"
    names = {re.sub(r"[^A-Za-z0-9]", "-", str(p)) for p in (main, main.resolve())}
    try:
        found = [p for p in base.iterdir() if p.is_dir()]
    except OSError:
        return []
    return sorted(
        p
        for p in found
        if p.name in names or any(p.name.startswith(n + "--claude-worktrees-") for n in names)
    )


def _only_tool_results(content: object) -> bool:
    """A user entry that is a tool's answer, not something the person typed."""
    return (
        isinstance(content, list)
        and bool(content)
        and all(isinstance(b, dict) and b.get("type") == "tool_result" for b in content)
    )


def _answers(entry: dict) -> list[str]:
    """The answers a person chose or typed in an `AskUserQuestion` dialog, from its result's entry:
    none when they dismissed it, it timed out empty, or the call failed."""
    found = entry.get("toolUseResult")
    answers = found.get("answers") if isinstance(found, dict) else None
    if not isinstance(answers, dict):
        return []
    return [a for a in answers.values() if isinstance(a, str) and a.strip()]


def _entry_text(content: object) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(
            b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text"
        )
    return ""


def _lines(path: Path) -> list[dict] | None:
    """A transcript's entries, skipping lines that aren't JSON objects; None when unreadable."""
    try:
        raw = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None
    out = []
    for line in raw:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if isinstance(entry, dict):
            out.append(entry)
    return out


# ---------------------------------------------------------------- one change's events


def _ts(entry: dict) -> datetime | None:
    raw = entry.get("timestamp")
    if not isinstance(raw, str):
        return None
    try:
        return datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        return None


def _names(ident: str, args: str) -> bool:
    """Whether a command's arguments name this change: `012`, `12`, `012-slug`."""
    number = int(re.match(r"\d+", ident).group(0)) if re.match(r"\d+", ident) else None
    for word in re.findall(r"[0-9][0-9a-z-]*", args):
        lead = re.match(r"\d+", word)
        if word == ident or (lead and number is not None and int(lead.group(0)) == number):
            return True
    return False


def _ends_with_question(text: str) -> bool:
    """Whether the agent's text ended with a question: its last line ends with `?`, or with `?`
    and the answers it offers, `…? (yes / edit the message)`, as a skill's WAIT does where no
    dialog can be shown; a closing quote, backtick or emphasis around it doesn't count."""
    lines = [ln for ln in text.splitlines() if ln.strip()]
    last = lines[-1].rstrip(" \t`*_\"'") if lines else ""
    return bool(re.search(r"\?(\s*\([^()]*\))?$", last))


def _harness(entry: dict) -> bool:
    """An entry the harness sent in the person's place: a background task's notice or a
    compaction summary. Never the person, whatever it quotes."""
    origin = entry.get("origin") if isinstance(entry.get("origin"), dict) else {}
    return origin.get("kind") == "task-notification" or bool(entry.get("isCompactSummary"))


def _reply(text: str) -> str:
    text = re.sub(r"<[^>]+>.*?</[^>]+>", " ", text, flags=re.S).strip()
    if APPROVE_RE.match(text):
        return "approve"
    if FIX_RE.match(text):
        return "fix"
    if REVISE_RE.search(text):
        return "revise"
    return "other"


def artifact(path: str, branch: str) -> str:
    """What a file is, by its path, absolute or relative to the worktree: the change's own
    `intent | spec | plan | notes | decisions` (`artifact` for its other files), `test`, `doc` or
    `code`. Public: whatever reads a change's diff classifies its files the same way. The path is
    dropped after."""
    path = path if path.startswith("/") else f"/{path}"
    # The change folder under `.sdlc/work/` or the old `work/`: both end in this.
    marker = f"/work/{branch}/"
    if marker in path:
        name = path.rsplit("/", 1)[-1].removesuffix(".md")
        return name if name in ("intent", "spec", "plan", "notes", "decisions") else "artifact"
    base = path.rsplit("/", 1)[-1]
    if "/tests/" in path or base.startswith("test_") or "_test." in base or ".test." in base:
        return "test"
    return "doc" if base.endswith(".md") else "code"


def _changed_lines(name: str, inp: dict) -> tuple[int, int]:
    def count(value: object) -> int:
        return len(value.splitlines()) if isinstance(value, str) else 0

    if name == "Write":
        return count(inp.get("content")), 0
    if name == "MultiEdit" and isinstance(inp.get("edits"), list):
        edits = [e for e in inp["edits"] if isinstance(e, dict)]
        return (
            sum(count(e.get("new_string")) for e in edits),
            sum(count(e.get("old_string")) for e in edits),
        )
    return count(inp.get("new_string") or inp.get("new_source")), count(inp.get("old_string"))


def _membership(entries: list[dict], branch: str, ident: str) -> list[bool]:
    """Which of one session's entries belong to the change: those on its branch; on `main`, from
    the session's last `/sdlc:intent` before it first reaches the branch; and from a
    `/sdlc:close` naming the change until what is typed after close's approval, the next skill,
    or another change's branch. A harness entry (`_harness()`) never marks either end, whatever
    skill it quotes."""
    on_branch = [e.get("gitBranch") == branch for e in entries]
    keep = list(on_branch)
    if any(on_branch):
        first = on_branch.index(True)
        start = None
        for i in range(first):
            m = SKILL_RE.search(_entry_text((entries[i].get("message") or {}).get("content")))
            person = entries[i].get("type") == "user" and not _harness(entries[i])
            if person and m and m.group(1) == "sdlc:intent":
                start = i
        if start is not None:
            for i in range(start, first):
                keep[i] = True
    # Close's own run: from its invocation until whatever the person types after approving it, the
    # next skill, or another change's branch. A session often goes on to other work after a close.
    for i, entry in enumerate(entries):
        if entry.get("type") != "user" or _harness(entry):
            continue
        text = _entry_text((entry.get("message") or {}).get("content"))
        m = SKILL_RE.search(text)
        args = ARGS_RE.search(text)
        if m and m.group(1) == "sdlc:close" and (on_branch[i] or (args and _names(ident, args[1]))):
            approved = False
            for j in range(i, len(entries)):
                other = entries[j].get("gitBranch")
                if j > i and DIR_RE.match(str(other or "")) and other != branch:
                    break
                content = (entries[j].get("message") or {}).get("content")
                typed = (
                    j > i
                    and entries[j].get("type") == "user"
                    and not entries[j].get("isMeta")
                    and not _harness(entries[j])
                    and not _only_tool_results(content)
                    and _entry_text(content).strip()
                )
                if typed and (approved or SKILL_RE.search(_entry_text(content))):
                    break
                if typed and _reply(_entry_text(content)) == "approve":
                    approved = True
                # Close's question answered in a dialog: its result, never typed.
                if j > i and any(_reply(a) == "approve" for a in _answers(entries[j])):
                    approved = True
                keep[j] = True
    _supervised(entries, branch, ident, keep)
    return keep


def _supervised(entries: list[dict], branch: str, ident: str, keep: list[bool]) -> None:
    """The factory's supervisor, a session in the main checkout carrying several changes: of it,
    a change keeps the `/sdlc-factory:build` the person typed naming it, which opens its span, and
    each dialog whose question names its `NNN-slug`, with the answer, so another change's command
    or dialog never closes or fills its span. Matched by the whole branch name: a number alone in
    a question (`at most 20 agent runs`) names nothing."""
    named = re.compile(rf"(?<![\w-]){re.escape(branch)}(?![\w-])")
    dialogs: set[str] = set()
    for i, entry in enumerate(entries):
        if keep[i] or _harness(entry):
            continue
        msg = entry.get("message") if isinstance(entry.get("message"), dict) else {}
        content = msg.get("content")
        if entry.get("type") == "user":
            text = _entry_text(content)
            m, args = SKILL_RE.search(text), ARGS_RE.search(text)
            typed = m and m.group(1) in ("sdlc-factory:build", "sdlc-factory:land")
            if typed and args and _names(ident, args[1]):
                keep[i] = True
            for block in content if isinstance(content, list) else []:
                if isinstance(block, dict) and block.get("tool_use_id") in dialogs:
                    keep[i] = True
        elif entry.get("type") == "assistant":
            for block in content if isinstance(content, list) else []:
                if not isinstance(block, dict) or block.get("name") != "AskUserQuestion":
                    continue
                inp = block.get("input") if isinstance(block.get("input"), dict) else {}
                asked = inp.get("questions") if isinstance(inp.get("questions"), list) else []
                said = " ".join(str(q.get("question", "")) for q in asked if isinstance(q, dict))
                if named.search(said):
                    keep[i] = True
                    dialogs.add(str(block.get("id")))


# A model the harness names when it, not a model, wrote an assistant entry: never a model run.
SYNTHETIC_MODEL = "<synthetic>"


def _runtime(entries: list[dict]) -> list[dict]:
    """What a run's entries ran on, as `runtime` events: one for each distinct Claude Code version
    (an entry's `version`) and each distinct model (an assistant entry's `message.model`), at the
    first entry carrying it. Never an empty value or the harness's `<synthetic>`."""
    found: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for e in entries:
        ts = _ts(e)
        if ts is None:
            continue
        msg = e.get("message") if isinstance(e.get("message"), dict) else {}
        model = msg.get("model") if e.get("type") == "assistant" else None
        for key, value in (("claude", e.get("version")), ("model", model)):
            if not isinstance(value, str) or not value.strip() or value == SYNTHETIC_MODEL:
                continue
            if (key, value) not in seen:
                seen.add((key, value))
                found.append({"ts": ts, "kind": "runtime", key: value})
    return found


def _usage(msg: dict) -> dict:
    usage = msg.get("usage") if isinstance(msg.get("usage"), dict) else {}
    return {
        TOKEN_KEYS[f]: usage.get(f) if isinstance(usage.get(f), int) else 0 for f in TOKEN_FIELDS
    }


# A workflow run's id, as its launch records it: the name of its agents' folder, so nothing else.
WORKFLOW_RUN_RE = re.compile(r"wf_[A-Za-z0-9-]+")


def _agent_transcripts(session: Path, entries: list[dict], started: set[str]) -> list[Path]:
    """The transcripts of the agents `entries` started, each once, for the session whose folder is
    `session`: each `subagents/agent-*.jsonl` whose `.meta.json` names a call in `started`, and
    each `subagents/workflows/<runId>/agent-*.jsonl` of a run launched in `entries`, by the
    `runId` on the result (`toolUseResult`) of a `Workflow` call in them (718). A run resumed
    under its id is launched twice into one folder, read once. An id shaped other than
    `WORKFLOW_RUN_RE`, a missing folder or an unreadable `.meta.json` gives nothing."""
    found = []
    for sub in sorted((session / "subagents").glob("agent-*.jsonl")):
        try:
            meta = json.loads(sub.with_suffix(".meta.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        parent = meta.get("toolUseId") if isinstance(meta, dict) else None
        if isinstance(parent, str) and parent in started:
            found.append(sub)
    workflows: set[str] = set()
    runs: set[str] = set()
    for e in entries:
        msg = e.get("message") if isinstance(e.get("message"), dict) else {}
        content = msg.get("content")
        blocks = [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
        if e.get("type") == "assistant":
            workflows.update(str(b.get("id")) for b in blocks if b.get("name") == "Workflow")
            continue
        launched = e.get("toolUseResult")
        run = launched.get("runId") if isinstance(launched, dict) else None
        if not isinstance(run, str) or not WORKFLOW_RUN_RE.fullmatch(run):
            continue
        answered = {str(b.get("tool_use_id")) for b in blocks if b.get("type") == "tool_result"}
        if answered & workflows:
            runs.add(run)
    for run in sorted(runs):
        found.extend(sorted((session / "subagents" / "workflows" / run).glob("agent-*.jsonl")))
    return found


def _subagent(path: Path, branch: str, check: str | None = None) -> dict | None:
    """One sub-agent's run, from its transcript and the `.meta.json` beside it: role, time and
    tokens, its edits, as `edit` events tagged with its role (the factory's builder writes the
    code), and the tool prompts the person answered for it, as `permission` events: they stop the
    person as the session's own do."""
    try:
        meta = json.loads(path.with_suffix(".meta.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(meta, dict):
        return None
    found = _run(_lines(path) or [], str(meta.get("agentType") or "agent"), branch, check)
    return found["events"] if found else None


# How an agent worked, each a count on its `Sdlc-Role` line (`_behaviour()`).
BEHAVIOURS = ("edits", "shell_edits", "bg", "tool_errors", "test_runs", "broke")


def _behaviour(state: dict, entry: dict, msg: dict, check: str | None) -> None:
    """One entry of a run, counted into `state`: each tool call by name, and `BEHAVIOURS`. A
    test run remembers whether an edit came since the run before it, so its result can say
    `broke`. Only counts leave: never a command, a path or an output."""
    count = state["behaviour"]
    content = msg.get("content")
    blocks = [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
    if entry.get("type") == "assistant":
        for block in blocks:
            if block.get("type") != "tool_use":
                continue
            name = str(block.get("name") or "")
            inp = block.get("input") if isinstance(block.get("input"), dict) else {}
            called = _prompt_name(name, inp)
            state["calls"][called] = state["calls"].get(called, 0) + 1
            if name in EDIT_TOOLS:
                count["edits"] += 1
                state["dirty"] = True
            if name not in SHELL_TOOLS:
                continue
            writes, bg, test = _shell(str(inp.get("command") or ""), check, name)
            if writes:
                count["shell_edits"] += 1
                state["dirty"] = True
            if bg:
                count["bg"] += 1
                state["bg"].add(str(block.get("id")))
            if test:
                count["test_runs"] += 1
                state["tests"][str(block.get("id"))] = state["dirty"]
                state["dirty"] = False
        return
    found = entry.get("toolUseResult")
    moved = isinstance(found, dict) and isinstance(found.get("backgroundTaskId"), str)
    for block in blocks:
        if block.get("type") != "tool_result":
            continue
        use = str(block.get("tool_use_id"))
        count["tool_errors"] += 1 if block.get("is_error") else 0
        if moved and use not in state["bg"]:
            count["bg"] += 1
            state["bg"].add(use)
        if state["tests"].pop(use, False) and BROKE_RE.search(_entry_text(block.get("content"))):
            count["broke"] += 1


def _run(
    entries: list[dict], role: str, branch: str, check: str | None = None, model: str | None = None
) -> dict | None:
    """One agent's run as `role`, from its entries: a sub-agent's transcript, or a whole session
    the factory ran as that agent (`claude -p --agent`). Its `subagent` event and edits, and the
    `Agent` calls it made, whose own sub-agents are its to count. The event carries how the run
    worked (`behaviour`, `calls`), counted in this same loop, None when counting failed, and
    the `model` the factory ran it on, when known."""
    stamps = [t for t in (_ts(e) for e in entries) if t]
    tokens = dict.fromkeys(TOKEN_KEYS.values(), 0)
    edits = []
    seen: set[str] = set()
    uses: dict[str, tuple[str, dict]] = {}
    calls: dict[str, dict] = {}
    agents: set[str] = set()
    state: dict | None = {
        "behaviour": dict.fromkeys(BEHAVIOURS, 0), "calls": {}, "dirty": False, "tests": {},
        "bg": set(),
    }  # fmt: skip
    for e in entries:
        msg = e.get("message") if isinstance(e.get("message"), dict) else {}
        if state is not None and _ts(e) and e.get("type") in ("user", "assistant"):
            try:
                _behaviour(state, e, msg, check)
            except Exception:  # a shape nobody planned for: only these counts are lost
                state = None
        if e.get("type") == "user" and _ts(e):
            edits.extend({"ts": _ts(e), **p} for p in _prompts(e, msg.get("content"), uses))
            _answered(msg.get("content"), calls)
        if e.get("type") != "assistant":
            continue
        if isinstance(msg.get("usage"), dict) and msg.get("id") not in seen:
            seen.add(msg.get("id"))
            for k, v in _usage(msg).items():
                tokens[k] += v
        content = msg.get("content")
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                inp = block.get("input") if isinstance(block.get("input"), dict) else {}
                uses[str(block.get("id"))] = (str(block.get("name")), inp)
                if _ts(e):
                    call = _call(_ts(e), str(block.get("name") or ""), inp, role)
                    calls[str(block.get("id"))] = call
                    edits.append(call)
                if block.get("name") == "Agent":
                    agents.add(str(block.get("id")))
            if isinstance(block, dict) and block.get("name") in EDIT_TOOLS and _ts(e):
                inp = block.get("input") if isinstance(block.get("input"), dict) else {}
                target = str(inp.get("file_path") or inp.get("notebook_path") or "")
                added, removed = _changed_lines(block["name"], inp)
                edits.append(
                    {"ts": _ts(e), "kind": "edit", "artifact": artifact(target, branch),
                     "added": added, "removed": removed, "role": role}
                )  # fmt: skip
    if not stamps:
        return None
    run = {
        "ts": stamps[0],
        "kind": "subagent",
        "role": role,
        "ms": int((stamps[-1] - stamps[0]).total_seconds() * 1000),
        **tokens,
        "behaviour": state["behaviour"] if state else None,
        "calls": state["calls"] if state else None,
    }
    if model:
        run["model"] = model
    return {"events": [run, *edits, *_runtime(entries)], "agents": agents}


# The person's questions and plan gates: answered by the person, but counted as `question` and
# `gate`, never as a prompt to allow a tool.
NOT_PROMPTS = ("AskUserQuestion", "EnterPlanMode", "ExitPlanMode")
SEPARATORS = ("&&", "||", ";", "|")
# Programs whose subcommand is part of the name: what they were asked to do, never an argument.
SUBCOMMANDS = ("git", "gh")
PLUGIN_SCRIPTS = ("sdlc.py", "factory.py")


def _prompts(entry: dict, content: object, uses: dict[str, tuple[str, dict]]) -> list[dict]:
    """The tool prompts a user entry answers: a decision the person made (`user_temporary`, or
    `user_reject`), on a tool other than their own questions and plan gates. A `config` decision
    (a rule, the mode, the classifier) never stopped anyone."""
    decision = entry.get("permissionDecision")
    if not isinstance(decision, dict) or not str(decision.get("source", "")).startswith("user_"):
        return []
    found = []
    for block in content if isinstance(content, list) else []:
        if not isinstance(block, dict) or block.get("type") != "tool_result":
            continue
        tool, inp = uses.get(str(block.get("tool_use_id")), ("", {}))
        if tool in NOT_PROMPTS:
            continue
        rejected = decision.get("decision") == "reject"
        found.append({"kind": "permission", "name": _prompt_name(tool, inp), "rejected": rejected})
    return found


def _prompt_name(tool: str, inp: dict) -> str:
    """What a prompt was for, as names only: the tool, and for a shell (`SHELL_TOOLS`) the
    program's basename, with the subcommand for `git`, `gh` and the plugin's own scripts, led by
    the shell's own name. Never an argument, a path or a flag: `Bash:git:push`,
    `PowerShell:sdlc.py:accept`, `Edit`, or `unknown` for what can't be read."""
    if not tool:
        return "unknown"
    if tool not in SHELL_TOOLS:
        return _word(tool)
    segments = _segments(str(inp.get("command") or ""))
    segment = next((s for s in segments if s and s[0] != "cd"), [])
    while segment and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", segment[0]):
        segment = segment[1:]
    if not segment:
        return f"{tool}:unknown"
    program, rest = Path(segment[0]).name, segment[1:]
    parts = [program]
    if program in SUBCOMMANDS:
        parts.append(_subcommand(rest))
    elif program == "uv" and "--script" in rest:
        after = rest[rest.index("--script") + 1 :]
        script = Path(after[0]).name if after else "unknown"
        if script in PLUGIN_SCRIPTS:  # the plugin's own script is what ran, not uv
            parts = [script, _subcommand(after[1:])]
    return f"{tool}:" + ":".join(_word(p) or "unknown" for p in parts)


def _segments(command: str) -> list[list[str]]:
    """A shell command's words, split into the segments its `&&`, `||`, `;` and `|` separate."""
    try:
        words = shlex.split(command)
    except ValueError:
        words = command.split()
    segments: list[list[str]] = [[]]
    for word in words:
        if word in SEPARATORS:
            segments.append([])
        else:
            segments[-1].append(word)
    return segments


# Test runners by program, or program and subcommand, looked up past `uv run`, `npx` and kin.
TEST_RUNNERS = (
    "pytest", "tox", "nox", "jest", "vitest", "mocha", "rspec",
    "go test", "cargo test", "npm test", "pnpm test", "yarn test", "make test",
)  # fmt: skip
# A run that couldn't even parse or import the code: `broke=` once an edit came before it.
BROKE_RE = re.compile(
    r"SyntaxError|IndentationError|ImportError|ModuleNotFoundError|ERROR collecting|"
    r"Cannot find module|syntax error"
)
# Where a redirect writes nothing the change keeps.
SCRATCH = ("/dev/", "/tmp/", "/private/tmp/", "/var/folders/", "$TMPDIR", "${TMPDIR}")
INTERPRETERS = re.compile(r"^python(\d+(\.\d+)?)?$")
SCRIPT_WRITES = re.compile(
    r"write_text\(|\.write\(|\bopen\((?:[^)]*,\s*)?(?:mode\s*=\s*)?['\"][bt+]*[wa][bt+]*['\"]"
)
HEREDOC_RE = re.compile(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n(.*?)(?:\n[ \t]*\2[ \t]*(?=\n|$)|\Z)", re.S)
QUOTED_RE = re.compile(r"'[^']*'|\"(?:[^\"\\]|\\.)*\"")
REDIRECT_RE = re.compile(r"(?<![\w<>&-])1?>{1,2}(?![>&])\s*([^\s;|&<>()]*)")
# PowerShell's own cmdlets that write a file, matched case-insensitively in any shell call, since
# no other program has their names; and their aliases, read only in a `PowerShell` call, since a
# `Bash` call's `ac` is the accounting command and its `ni` @antfu/ni's. `sc` is never one:
# PowerShell 7 runs `sc.exe` for it.
PS_WRITES = ("set-content", "out-file", "add-content", "new-item")
PS_WRITE_ALIASES = ("ac", "ni")
# `uv run`'s options that take a value, so the value isn't the program.
UV_VALUED = (
    "--group", "--only-group", "--with", "--with-requirements", "--python", "-p", "--project",
    "--directory", "--extra", "--package", "--env-file",
)  # fmt: skip


def _program(words: list[str]) -> list[str]:
    """A segment from its program on: past `VAR=` assignments, `uv run [opts]`, `uvx`, `npx` and
    `python -m`, with the program as its basename."""
    words = list(words)
    while words and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", words[0]):
        words = words[1:]
    if words[:2] == ["uv", "run"]:
        words, skip = words[2:], False
        while words and (skip or words[0].startswith("-")):
            skip = not skip and words[0] in UV_VALUED
            words = words[1:]
    elif words and words[0] in ("uvx", "npx"):
        # From the first word that isn't a flag: the program, and every word after it.
        at = next((i for i, w in enumerate(words) if i and not w.startswith("-")), len(words))
        words = words[at:]
    if words and INTERPRETERS.match(Path(words[0]).name) and words[1:2] == ["-m"]:
        words = words[2:]
    return [Path(words[0]).name, *words[1:]] if words else []


def _shell(command: str, check: str | None, tool: str = "Bash") -> tuple[bool, bool, bool]:
    """What a shell command did (`Bash` or `PowerShell`), by its shape alone: whether it wrote a
    file (a redirect outside `SCRATCH`, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, an
    inline interpreter script that writes, a PowerShell cmdlet in `PS_WRITES`, or, when `tool` is
    `PowerShell`, one of `PS_WRITE_ALIASES`; `New-Item` but of a directory), whether it went to
    the background (a lone `&`), and whether it ran tests (the host's check, the hand gate, the
    factory's `check`, or `TEST_RUNNERS`). Each is a lower bound: a shape not named is missed."""
    line = command.strip()
    test = bool(check and line.startswith(check)) or bool(HAND_GATE_RE.search(line))
    test = test or bool(FACTORY_CHECK_RE.search(line))
    writes = False
    # A heredoc's body is text, never shell: blanked, and read only as an interpreter's script.
    for m in HEREDOC_RE.finditer(command):
        before = command[: m.start()].rsplit("\n", 1)[-1]
        if any(
            INTERPRETERS.match(Path(w).name) for s in _segments(before) for w in _program(s)[:1]
        ):
            writes = writes or bool(SCRIPT_WRITES.search(m.group(3)))
    shell = HEREDOC_RE.sub(lambda m: m.group(0).split("\n", 1)[0], command)
    for row in shell.splitlines():
        for words in _segments(row):
            words = _program(words)
            if not words:
                continue
            program, rest = words[0], words[1:]
            if INTERPRETERS.match(program) and "-c" in rest[:-1]:
                writes = writes or bool(SCRIPT_WRITES.search(rest[rest.index("-c") + 1]))
            elif (
                program in ("tee", "patch")
                or (program == "git" and _subcommand(rest) == "apply")
                or (program in ("sed", "perl") and any(
                    re.match(r"^-[A-Za-z]*i", w) or w == "--in-place" for w in rest
                ))
            ):  # fmt: skip
                writes = True
            elif program.lower() in PS_WRITES or (
                tool == "PowerShell" and program.lower() in PS_WRITE_ALIASES
            ):
                # `-ItemType Directory` (or `-ItemType:Directory`) makes no file.
                writes = writes or not any(
                    w.lower().rsplit(":", 1)[-1] == "directory" for w in rest
                )
            two = f"{program} {rest[0]}" if rest else program
            test = test or program in TEST_RUNNERS or two in TEST_RUNNERS
    # Quoted text is never a redirect: its shell characters are neutralised, its quotes dropped.
    bare = QUOTED_RE.sub(lambda m: re.sub(r"[<>|;&\s]", "_", m.group(0)[1:-1]) or "_", shell)
    for target in REDIRECT_RE.findall(bare):
        if target and not target.startswith(SCRATCH):
            writes = True
    # A lone `&` anywhere: never `&&`, `>&`, `<&`, `&>`, `|&` or an escaped `\&`.
    bg = bool(re.search(r"(?<![&>|<\\])&(?![&>])", bare))
    return writes, bg, test


# Options that take a value of their own (`git -C <dir>`), so the value isn't the subcommand.
VALUED = ("-C", "-c", "-R", "--repo", "--git-dir", "--work-tree")


def _subcommand(words: list[str]) -> str:
    skip = False
    for word in words:
        if skip:
            skip = False
        elif word in VALUED:
            skip = True
        elif not word.startswith("-"):
            return word
    return "unknown"


def _started(
    events: list[dict],
    ts: datetime,
    skill: str,
    last_human: tuple[dict, str, str | None] | None,
    skill_since: bool,
) -> None:
    """A plugin skill the session started with the Skill tool, as the `skill` event a typed one
    makes. The one the person typed is already counted; one the person asked for in plain text
    (` /sdlc:ship`) opens where they asked, and their message is the command, no stop; one
    started unasked opens at the call."""
    human, text, typed = last_human or (None, "", None)
    if typed == skill:
        return
    asked = re.search(rf"(?<![\w/-])/{re.escape(skill)}(?![\w-])", text)
    if human is not None and asked and not skill_since:
        at = next(i for i, e in enumerate(events) if e is human)
        events.insert(at, {"ts": human["ts"], "kind": "skill", "name": skill})
        human["command"] = human["plugin"] = True
        return
    events.append({"ts": ts, "kind": "skill", "name": skill})


def _words(text: str, command: bool) -> int:
    """How many words the person typed: a slash command's name and its arguments, else the text
    without the harness's tagged blocks around it. A count, never the words."""
    if command:
        args = ARGS_RE.search(text)
        return 1 + (len(args.group(1).split()) if args else 0)
    return len(re.sub(r"<[^>]+>.*?</[^>]+>", " ", text, flags=re.S).split())


def _call(ts: datetime, tool: str, inp: dict, role: str | None = None) -> dict:
    """One tool call as a `tool` event: its name as a prompt's is, its error unknown until its
    result is read."""
    call = {"ts": ts, "kind": "tool", "name": _prompt_name(tool, inp), "error": None}
    if role:
        call["role"] = role
    return call


def _answered(content: object, calls: dict[str, dict]) -> None:
    """Each tool result in a user entry sets its call's `error`."""
    for block in content if isinstance(content, list) else []:
        if isinstance(block, dict) and block.get("type") == "tool_result":
            call = calls.get(str(block.get("tool_use_id")))
            if call is not None:
                call["error"] = bool(block.get("is_error"))


def _started_skill(text: str, active: str | None) -> str | None:
    """The skill the person has started once they sent `text`: the plugin skill a typed slash
    command names (`<command-message>` first or not), or one sent as text, `/sdlc:ship`; None for
    any other typed command; else `active`, unchanged by a plain reply."""
    text = MESSAGE_RE.sub("", text, count=1)
    if COMMAND_RE.match(text):
        skill = SKILL_RE.match(text.lstrip())
        return skill[1] if skill else None
    typed = TEXT_COMMAND_RE.match(text)
    return typed[1] if typed else active


def by_hand(events: list[dict]) -> list[str]:
    """Each stage, in `STAGES` order, that a `step` event ran under a skill that doesn't run it
    (`BY_HAND_OPENERS`), or under none: the stages of a change run outside their skill (428)."""
    found = {
        e["stage"]
        for e in events
        if e.get("kind") == "step" and e.get("skill") not in BY_HAND_OPENERS.get(e["stage"], ())
    }
    return [s for s in STAGES if s in found]


def read_events(
    dirs: list[Path],
    branch: str,
    ident: str,
    check_cmd: str | None,
    roles: dict[str, str] | None = None,
    models: dict[str, str] | None = None,
) -> list[dict]:
    """The change's events from every session in `dirs`, oldest first. Numbers and names only.
    `roles` names the sessions the factory ran as one of its agents, by session id (a transcript's
    file is named by it): each is one `subagent` run of that role, with its own sub-agents, never
    the person's stages. `models` names the model each such session ran on, by the same id (the
    change's `runs/costs.jsonl`): it goes on that run's `subagent` event as `model`."""
    events: list[dict] = []
    check = (check_cmd or "").strip()
    for folder in dirs:
        for path in sorted(folder.glob("*.jsonl")):
            entries = _lines(path)
            if not entries:
                continue
            keep = _membership(entries, branch, ident)
            if not any(keep):
                continue
            if roles and path.stem in roles:
                kept = [e for e, k in zip(entries, keep, strict=True) if k]
                found = _run(kept, roles[path.stem], branch, check or None,
                             (models or {}).get(path.stem))  # fmt: skip
                if found:
                    events.extend(found["events"])
                    mine = [e for e in kept if _ts(e)]
                    for sub in _agent_transcripts(folder / path.stem, mine, found["agents"]):
                        events.extend(_subagent(sub, branch, check or None) or [])
                continue
            checks: dict[str, datetime] = {}
            dialogs: dict[str, datetime] = {}  # AskUserQuestion calls awaiting their answer
            agents: set[str] = set()
            seen: set[str] = set()
            uses: dict[str, tuple[str, dict]] = {}
            calls: dict[str, dict] = {}  # each tool call's event, by its id, for its result
            modes: set[str] = set()
            last: datetime | None = None
            asked = False  # whether the agent's last text ended with a question
            # The person's last message: its human event, its text and the skill it typed; and
            # whether a skill has started since it.
            last_human: tuple[dict, str, str | None] | None = None
            skill_since = False
            # Plugin skills the Skill tool was asked to start, by call: counted once one ran.
            pending: dict[str, tuple[str, datetime]] = {}
            # The skill the person last started (`_started_skill()`), for each `step`'s `skill`.
            active: str | None = None
            # The person's last message, while it is a command no agent output has followed yet.
            typed: dict | None = None

            for entry, mine in zip(entries, keep, strict=True):
                ts = _ts(entry)
                if not mine or ts is None:
                    continue
                last = ts
                kind = entry.get("type")
                msg = entry.get("message") if isinstance(entry.get("message"), dict) else {}
                content = msg.get("content")
                if kind == "system" and entry.get("subtype") == "turn_duration":
                    ms = entry.get("durationMs")
                    ms = ms if isinstance(ms, int) else 0
                    events.append({"ts": ts, "kind": "turn", "ms": ms})
                elif kind == "user":
                    mode = entry.get("permissionMode")
                    if isinstance(mode, str) and mode != "plan":
                        modes.add(mode)
                    events.extend({"ts": ts, **p} for p in _prompts(entry, content, uses))
                    _answered(content, calls)
                    if isinstance(content, list):
                        for block in content:
                            if not isinstance(block, dict) or block.get("type") != "tool_result":
                                continue
                            use = block.get("tool_use_id")
                            if use in checks:
                                ok = not block.get("is_error")
                                events.append({"ts": ts, "kind": "check", "ok": ok})
                            elif use in pending:
                                skill, called = pending.pop(use)
                                if not block.get("is_error"):  # a refused call ran nothing
                                    _started(events, called, skill, last_human, skill_since)
                                    skill_since = True
                                    active = skill
                            elif use in dialogs:
                                asked_at = dialogs.pop(use)
                                chosen = [] if block.get("is_error") else _answers(entry)
                                if chosen:  # dismissed, empty or refused: no answer, no stop
                                    events.append({
                                        "ts": ts, "kind": "answer", "reply": _reply(chosen[0]),
                                        "waited": max(0.0, (ts - asked_at).total_seconds()),
                                    })  # fmt: skip
                    if entry.get("isMeta") or _only_tool_results(content):
                        continue
                    if _harness(entry):
                        events.append({"ts": ts, "kind": "harness"})
                        continue
                    text = _entry_text(content)
                    if COMMAND_OUTPUT_RE.match(text):
                        continue
                    active = _started_skill(text, active)
                    m = SKILL_RE.search(text)
                    if m:
                        events.append({"ts": ts, "kind": "skill", "name": m.group(1)})
                    if text.strip():
                        command = bool(m or COMMAND_RE.match(text))
                        interrupt = bool(INTERRUPT_RE.match(text))
                        human = {
                            "ts": ts, "kind": "human", "reply": _reply(text),
                            "command": command, "plugin": bool(m),
                            "asked": asked, "interrupt": interrupt,
                            "words": 0 if interrupt else _words(text, command),
                        }  # fmt: skip
                        events.append(human)
                        typed = human if command else None
                        last_human = (human, text, m.group(1) if m else None)
                        skill_since = bool(m)
                elif kind == "assistant":
                    if typed is not None:
                        typed["started"] = True
                        typed = None
                    mid = msg.get("id")
                    if isinstance(msg.get("usage"), dict) and mid not in seen:
                        if isinstance(mid, str):
                            seen.add(mid)
                        events.append({"ts": ts, "kind": "tokens", **_usage(msg)})
                    for block in content if isinstance(content, list) else []:
                        if not isinstance(block, dict):
                            continue
                        said = block.get("text") if block.get("type") == "text" else None
                        if isinstance(said, str) and said.strip():
                            asked = _ends_with_question(said)
                        if block.get("type") != "tool_use":
                            continue
                        name = block.get("name")
                        inp = block.get("input") if isinstance(block.get("input"), dict) else {}
                        uses[str(block.get("id"))] = (str(name), inp)
                        calls[str(block.get("id"))] = _call(ts, str(name or ""), inp)
                        events.append(calls[str(block.get("id"))])
                        if name in EDIT_TOOLS:
                            target = str(inp.get("file_path") or inp.get("notebook_path") or "")
                            added, removed = _changed_lines(name, inp)
                            events.append(
                                {"ts": ts, "kind": "edit", "artifact": artifact(target, branch),
                                 "added": added, "removed": removed}
                            )  # fmt: skip
                            new = inp.get("new_string") or inp.get("content") or ""
                            stage = STAGE_LINE_RE.search(new) if isinstance(new, str) else None
                            if target.endswith(f"/work/{branch}/intent.md") and stage:
                                events.append({"ts": ts, "kind": "stage", "to": stage.group(1)})
                        elif name in ("EnterPlanMode", "ExitPlanMode"):
                            action = "enter" if name == "EnterPlanMode" else "exit"
                            events.append({"ts": ts, "kind": "plan", "action": action})
                        elif name == "Skill":
                            skill = inp.get("skill")
                            if isinstance(skill, str) and SKILL_NAME_RE.match(skill):
                                pending[str(block.get("id"))] = (skill, ts)
                        elif name == "AskUserQuestion":
                            events.append({"ts": ts, "kind": "question"})
                            dialogs[str(block.get("id"))] = ts
                        elif name in SHELL_TOOLS:
                            # The gate, alone or piped on (`./check.sh 2>&1 | tail`), or run
                            # through `sdlc.py gate` or `factory.py check`, which run the base
                            # branch's.
                            line = str(inp.get("command", "")).strip()
                            for step in STEP_RUN_RE.findall(line):
                                stage = STEP_STAGES[step]
                                events.append(
                                    {"ts": ts, "kind": "step", "name": step, "stage": stage,
                                     "skill": active}
                                )  # fmt: skip
                            ran = HAND_GATE_RE.search(line) or FACTORY_CHECK_RE.search(line)
                            if (check and line.startswith(check)) or ran:
                                checks[str(block.get("id"))] = ts
                        elif name == "Agent":
                            agents.add(str(block.get("id")))
            if last is not None:
                events.append({"ts": last, "kind": "mode", "modes": sorted(modes)})
            kept = [e for e, k in zip(entries, keep, strict=True) if k]
            events.extend(_runtime(kept))
            mine = [e for e in kept if _ts(e)]
            for sub in _agent_transcripts(folder / path.stem, mine, agents):
                events.extend(_subagent(sub, branch, check or None) or [])
    events.sort(key=lambda e: e["ts"])
    return events


# ---------------------------------------------------------------- what they add up to


def _minutes(seconds: float) -> int:
    return int(round(seconds / 60))


def _blank_stage() -> dict:
    return {
        "segments": 0,
        "elapsed": 0.0,
        "agent": 0.0,
        "response": [],
        "away": 0.0,
        "blocked": 0.0,
        "gate": 0,
        "question": 0,
        "extra": 0,
        "kinds": dict.fromkeys(EXTRA_KINDS, 0),
        "harness": 0,
        "command": 0,
        "prompts": 0,
        "reply": [],
        "checks": 0,
        "checks_failed": 0,
        "edits": {},
        "words": 0,
        "tools": {},
        **dict.fromkeys(TOKEN_KEYS.values(), 0),
    }


def _active(stage: dict) -> bool:
    """Whether anything was counted in a stage, seen as a segment or not."""
    counted = (
        "agent", "away", "blocked", "gate", "question", "extra", "harness", "command", "prompts",
        "checks", "words",
    )  # fmt: skip
    return bool(
        stage["response"]
        or stage["edits"]
        or stage["tools"]
        or any(stage[k] for k in counted)
        or any(stage[k] for k in TOKEN_KEYS.values())
    )


def _stage_of(event: dict) -> str | None:
    if event["kind"] == "skill":
        return SKILL_STAGE.get(event["name"])
    if event["kind"] == "stage":
        return STAGE_EDIT.get(event["to"])
    if event["kind"] == "plan" and event["action"] == "enter":
        return "build"
    return None


STOP_KINDS = ("gate", "question", "extra")


def stops(stage: dict) -> int | None:
    """A stage's stops: its gates, questions and extra stops, the one rule `summarize()`'s total
    and the change records' `stage` rows (812 R1) share; None when any of the three is not a
    number, as on a `Sdlc-Stage` line from before `extra`."""
    counts = [stage.get(k) for k in STOP_KINDS]
    if any(not isinstance(v, int | float) or isinstance(v, bool) for v in counts):
        return None
    return sum(counts)


def summarize(
    events: list[dict],
    dep_closes: dict[str, datetime | None],
    cfg: dict,
    way: str,
    tier: int,
    landed: str | None = None,
) -> dict:
    """Stages as segments, the four clocks, stops against the gates required, and tokens, from
    one change's events. `dep_closes` maps each `depends_on:` change to when its `Close` commit
    landed (None while it hasn't): an idle gap before then is blocked, not away."""
    idle = cfg["idle_minutes"] * 60
    stages = {s: _blank_stage() for s in STAGES}
    roles: dict[str, dict] = {}
    by_prompt: dict[str, dict] = {}
    by_tool: dict[str, dict] = {}
    prompt_modes: set[str] = set()
    blocked_by = dict.fromkeys(dep_closes, 0.0)
    stopped: list[dict] = []
    segments: list[dict] = []
    current: str | None = None
    furthest = -1
    reenter = 0
    turn_end: datetime | None = None
    turn_stage = "intent"
    turns: list[tuple[datetime, float, str]] = []  # (end, seconds, stage at its end)
    span: dict | None = None  # the gated skill whose stops are being gathered

    def wait(stage: str, start: datetime, end: datetime) -> None:
        """The person's wait from `start` to `end`: a response when short, else blocked by an
        open dependency or away."""
        gap = (end - start).total_seconds()
        waited = stages[stage]
        if gap <= idle:
            waited["response"].append(gap)
            return
        blocked = 0.0
        for dep, closed in dep_closes.items():
            until = end if closed is None else min(end, closed)
            part = max(0.0, (until - start).total_seconds())
            blocked_by[dep] += part
            blocked = max(blocked, part)
        waited["blocked"] += blocked
        waited["away"] += gap - blocked

    def close_span() -> None:
        if not span or not span["stops"]:
            return
        # A dialog nobody answered can't be the gate: it stays the question it was.
        answered = [s for s in span["stops"] if s["reply"] is not None]
        placement = GATES[span["skill"]]
        if not answered:
            pick = None
        elif placement == "first_approval":
            pick = next((s for s in answered if s["reply"] == "approve"), answered[0])
        else:
            # The WAIT is the last approval: a request typed after it ("now start the plan") is
            # the person moving on, not the gate.
            approvals = [s for s in answered if s["reply"] == "approve"]
            pick = approvals[-1] if approvals else answered[-1]
        after = False
        for stop in span["stops"]:
            if stop is pick:
                stop["kind"] = "gate"
                after = True
            elif stop.get("dialog") or placement != "last":
                stop["kind"] = "question"
            elif after:
                stop["why"] = "after_gate"
                stop["skill"] = span["skill"]
            elif stop["reply"] in ("revise", "fix"):
                stop["why"] = stop["reply"]
        stopped.extend(span["stops"])

    for event in events:
        if event["kind"] == "mode":  # a session's modes, not a moment: it moves no clock
            prompt_modes.update(event["modes"])
            continue
        if event["kind"] == "runtime":  # what ran, not a moment: it moves no clock either
            continue
        opens = _stage_of(event)
        if opens and opens != current:
            if segments:
                segments[-1]["end"] = event["ts"]
            order = STAGES.index(opens)
            if order < furthest:
                reenter += 1
            furthest = max(furthest, order)
            current = opens
            segments.append({"stage": opens, "start": event["ts"], "end": event["ts"]})
            stages[opens]["segments"] += 1
        here = stages[current or "intent"]
        if segments:
            segments[-1]["end"] = event["ts"]
        kind = event["kind"]
        if kind == "skill":
            close_span()
            span = {"skill": event["name"], "stops": []} if event["name"] in GATES else None
        elif kind == "turn":
            turns.append((event["ts"], event["ms"] / 1000, current or "intent"))
            turn_end, turn_stage = event["ts"], current or "intent"
        elif kind == "harness":  # the harness spoke, not the person: no wait ends, no stop
            here["harness"] += 1
        elif kind == "human":
            here["words"] += event.get("words") or 0
            other = event["command"] and not event.get("plugin", True)
            if other:
                stages[turn_stage if turn_end is not None else current or "intent"]["command"] += 1
            if turn_end is not None:
                wait(turn_stage, turn_end, event["ts"])
                if not event["command"]:
                    why = (
                        "interrupt" if event.get("interrupt")
                        else "asked" if event.get("asked")
                        else "unprompted"
                    )  # fmt: skip
                    stop = {
                        "stage": turn_stage, "kind": "extra", "reply": event["reply"], "why": why,
                    }  # fmt: skip
                    if span is not None:
                        span["stops"].append(stop)
                    else:
                        stopped.append(stop)
            # A command that starts no turn leaves the person there: the next reply ends the wait.
            keep = other and turn_end is not None and not event.get("started")
            turn_end = event["ts"] if keep else None
        elif kind == "plan" and event["action"] == "exit":
            stopped.append({"stage": current or "build", "kind": "gate", "reply": "approve"})
        elif kind == "question":
            stop = {"stage": current or "intent", "kind": "question", "reply": None}
            if span is not None:  # it may be the gate: its answer decides
                span["stops"].append({**stop, "kind": "extra", "dialog": True})
            else:
                stopped.append(stop)
        elif kind == "answer":
            # Waited inside the turn: the person's time. A turn's duration already leaves it out.
            start = event["ts"] - timedelta(seconds=event["waited"])
            wait(current or "intent", start, event["ts"])
            stops_now = span["stops"] if span else []
            asking = [s for s in stops_now if s.get("dialog") and not s["reply"]]
            if asking:
                asking[0]["reply"] = event["reply"]
        elif kind == "permission":
            here["prompts"] += 1
            asked = by_prompt.setdefault(event["name"], {"asked": 0, "rejected": 0})
            asked["asked"] += 1
            asked["rejected"] += 1 if event["rejected"] else 0
        elif kind == "tool":
            name = event["name"]
            here["tools"][name] = here["tools"].get(name, 0) + 1
            row = by_tool.setdefault(name, {"calls": 0, "errors": 0})
            row["calls"] += 1
            row["errors"] += 1 if event["error"] else 0
        elif kind == "check":
            here["checks"] += 1
            here["checks_failed"] += 0 if event["ok"] else 1
        elif kind == "edit":
            here["edits"][event["artifact"]] = here["edits"].get(event["artifact"], 0) + 1
        elif kind == "tokens":
            for k in TOKEN_KEYS.values():
                here[k] += event[k]
        elif kind == "subagent":
            role = roles.setdefault(
                event["role"], {"runs": 0, "agent": 0.0, **dict.fromkeys(TOKEN_KEYS.values(), 0)}
            )
            role["runs"] += 1
            role["agent"] += event["ms"] / 1000
            for k in TOKEN_KEYS.values():
                role[k] += event[k]
            if event.get("model"):
                role.setdefault("models", set()).add(event["model"])
            if "behaviour" not in event:  # counted by nothing: no counts, never zeros
                role["_unrecorded"] = True
            elif event["behaviour"] is None or event.get("calls") is None:
                role["_failed"] = True
            else:
                sums = role.setdefault("behaviour", dict.fromkeys(BEHAVIOURS, 0))
                for k in BEHAVIOURS:
                    sums[k] += event["behaviour"].get(k, 0)
                called = role.setdefault("calls", {})
                for name, n in event["calls"].items():
                    called[name] = called.get(name, 0) + n
    close_span()
    # A role whose counting failed in any run keeps none of how it worked, and coverage says so.
    behaviour_failed = False
    for role in roles.values():
        failed, unrecorded = role.pop("_failed", False), role.pop("_unrecorded", False)
        if failed or unrecorded:
            role.pop("behaviour", None)
            role.pop("calls", None)
        if failed:
            role.pop("models", None)
            behaviour_failed = True
        if "models" in role:
            role["models"] = sorted(role["models"])

    for seg in segments:
        stages[seg["stage"]]["elapsed"] += (seg["end"] - seg["start"]).total_seconds()
    # A turn can outlast a stage (a whole build in one turn that ends after `stage: test`), so its
    # time goes to each segment it overlaps, and only what falls outside them to its last stage.
    for end, seconds, last in turns:
        start = end.timestamp() - seconds
        placed = 0.0
        for seg in segments:
            lo = max(start, seg["start"].timestamp())
            hi = min(end.timestamp(), seg["end"].timestamp())
            if hi > lo:
                stages[seg["stage"]]["agent"] += hi - lo
                placed += hi - lo
        stages[last]["agent"] += max(0.0, seconds - placed)
    after_gate: dict[str, int] = {}
    for stop in stopped:
        stage = stages[stop["stage"]]
        stage[stop["kind"]] += 1
        if stop["kind"] == "gate":
            stage["reply"].append(stop["reply"])
        elif stop["kind"] == "extra":
            stage["kinds"][stop.get("why") or "unprompted"] += 1
            if stop.get("why") == "after_gate":
                after_gate[stop["skill"]] = after_gate.get(stop["skill"], 0) + 1

    plan_made = any(e["kind"] == "plan" and e["action"] == "exit" for e in events)
    required = list(REQUIRED.get((way, tier), REQUIRED[("manual", 2)]))
    if way == "manual" and tier == 1 and plan_made:
        required.insert(1, "plan")
    specced = any(e["kind"] == "skill" and e["name"] in SPEC_SKILLS for e in events)
    if way == "factory" and tier == 2 and specced:
        required.insert(1, "spec")
    # Landed by `/sdlc-factory:land` (`Sdlc-Landed` on its commit): one gate stood for ship's and
    # close's, and when it passed itself (`auto`) it is counted apart, never as the person's.
    if landed:
        required = [g for g in required if g not in ("ship", "close")] + ["land"]
    seen = [s for s in STAGES if stages[s]["segments"]]
    for name, row in by_tool.items():
        row.update({s: v["tools"][name] for s, v in stages.items() if v["tools"].get(name)})
    totals = {
        "elapsed": sum(s["elapsed"] for s in stages.values()),
        "agent": sum(s["agent"] for s in stages.values()) + sum(r["agent"] for r in roles.values()),
        "response": sum(sum(s["response"]) for s in stages.values()),
        "away": sum(s["away"] for s in stages.values()),
        "blocked": sum(s["blocked"] for s in stages.values()),
        "stops": sum(stops(s) for s in stages.values()),
        "required": len(required),
        # Measured against its own gates: a change that stops only at them is on target.
        "target": len(required) + cfg["stop_allowance"],
        "allowance": cfg["stop_allowance"],
        # Tool prompts the person answered, beside `stops`, never in it; and the modes they could
        # come in: in `auto`, the classifier decides and asks no one.
        "prompts": sum(s["prompts"] for s in stages.values()),
        "prompt_modes": ",".join(sorted(prompt_modes)) or "-",
        # Entries that are neither a stop nor the person's reply, beside `stops`: their presence
        # says this commit's `extra` leaves them out.
        "harness": sum(s["harness"] for s in stages.values()),
        "command": sum(s["command"] for s in stages.values()),
        "ship_runs": sum(1 for e in events if e["kind"] == "skill" and e["name"] == "sdlc:ship"),
        # A gate that passed itself: beside `stops`, never in it.
        "auto": 1 if landed == "auto" else 0,
        # A landing autopilot made (216): beside `auto`, never folded into it or the person's.
        **({"autopilot": 1} if landed == "autopilot" else {}),
        "reenter": reenter,
        # What the person typed, and every tool call: their presence says this commit counted them.
        "words": sum(s["words"] for s in stages.values()),
        "tools": sum(sum(s["tools"].values()) for s in stages.values()),
    }
    for k in TOKEN_KEYS.values():
        totals[k] = sum(s[k] for s in stages.values()) + sum(r[k] for r in roles.values())
    return {
        "mode": way,
        # The caller, which knows how many transcripts it read, puts that number first.
        "coverage": f"stages={','.join(seen) or 'none'}"
        + (" behaviour=failed" if behaviour_failed else ""),
        "totals": totals,
        # A stage seen, or one with activity before any stage opened (counted under intent), so
        # the stage lines always add up to the totals.
        "stages": {s: v for s, v in stages.items() if v["segments"] or _active(v)},
        "roles": roles,
        "prompts": by_prompt,
        "tools": by_tool,
        "blocked": blocked_by,
        "stops": stopped,
        # Each gated skill's stops typed after its WAIT was answered (`Sdlc-AfterGate`).
        "after_gate": after_gate,
        # Each plugin skill's runs, typed or started by the Skill tool (`Sdlc-Skill`).
        "skills": dict(Counter(e["name"] for e in events if e["kind"] == "skill")),
        "segments": segments,
        "required": required,
    }


def history_summary(elapsed_seconds: float, way: str, tier: int, cfg: dict, reason: str) -> dict:
    """What history alone gives when the transcripts can't be read: elapsed time, the way of
    running and the gates it requires. Says why."""
    required = REQUIRED.get((way, tier), REQUIRED[("manual", 2)])
    totals = {
        "elapsed": elapsed_seconds,
        "required": len(required),
        "target": len(required) + cfg["stop_allowance"],
        "allowance": cfg["stop_allowance"],
    }
    return {
        "mode": way,
        "coverage": f"none: {reason}",
        "totals": totals,
        "stages": {},
        "roles": {},
        "prompts": {},
        "tools": {},
        "blocked": {},
        "stops": [],
        "segments": [],
        "required": list(required),
    }


# ---------------------------------------------------------------- rework within a change

# Not retro's `rework` (a later change fixing this one): the trial and error inside one change, the
# happy path it measures against, and spikes, deliberate trial and error reported apart.
HAPPY_STAGES = ("intent", "design", "build", "test", "ship", "close")
SPEC_SKILLS = ("sdlc:spec", "sdlc-factory:spec")


def _walk(events: list[dict]) -> list[tuple[dict, str, str | None]]:
    """Each event with the stage it falls in and the gated skill whose span is open, by
    `summarize`'s own rules, for the counts that need order: what came before the first pass, an
    edit after its stage ended, a reply inside a skill's span."""
    current: str | None = None
    span: str | None = None
    out = []
    for event in events:
        opens = _stage_of(event)
        if opens:
            current = opens
        if event["kind"] == "skill":
            span = event["name"] if event["name"] in GATES else None
        out.append((event, current or "intent", span))
    return out


def _reentries(segments: list[dict]) -> int:
    """`summarize`'s re-entries, less any into or out of a spike: going back to explore, and
    coming back from it, is the spike's own trial and error."""
    furthest, count, prev = -1, 0, None
    for seg in segments:
        order = STAGES.index(seg["stage"])
        if order < furthest and "spike" not in (seg["stage"], prev):
            count += 1
        furthest, prev = max(furthest, order), seg["stage"]
    return count


def _revises(event: dict) -> bool:
    """A `revise` the person typed or chose in a dialog."""
    typed = event["kind"] == "human" and not event["command"]
    return (typed or event["kind"] == "answer") and event["reply"] == "revise"


def _revised(walked: list[tuple[dict, str, str | None]]) -> set[str]:
    """The gated skills a person answered `revise` inside. An upper bound, like the stops."""
    return {span for e, _, span in walked if span and _revises(e)}


def rework(
    events: list[dict], summary: dict, factory: dict | None, final: int | None, tier: int
) -> dict:
    """Trial and error inside the change, outside its spikes. Without events (no transcripts)
    only what the commit gives: the factory's files and the diff's size, never a zero standing in
    for a count nobody took."""
    out: dict = {}
    if events:
        walked = [w for w in _walk(events) if w[1] != "spike"]
        spec_edits = spec_lines = plan_edits = plan_lines = written = 0
        design_seen = design_done = coding = False
        checks: list[bool] = []
        for e, stage, _ in walked:
            design_seen = design_seen or stage == "design"
            design_done = design_done or (design_seen and stage != "design")
            if e["kind"] == "check":
                checks.append(e["ok"])
            if e["kind"] != "edit":
                continue
            lines = e["added"] + e["removed"]
            if e["artifact"] == "spec" and design_done:
                spec_edits, spec_lines = spec_edits + 1, spec_lines + lines
            if e["artifact"] == "plan" and coding:
                plan_edits, plan_lines = plan_edits + 1, plan_lines + lines
            if e["artifact"] in ("code", "test"):
                written += e["added"]
            coding = coding or e["artifact"] == "code"
        first_pass = checks.index(True) if True in checks else len(checks)
        revise = sum(1 for e, _, span in walked if span and _revises(e))
        out = {
            "spec_edits": spec_edits,
            "spec_lines": spec_lines,
            "plan_edits": plan_edits,
            "plan_lines": plan_lines,
            "revise": revise,
            "reenter": _reentries(summary["segments"]),
            "check_fail_first": first_pass,
            "check_fail": checks.count(False),
            "ship_reruns": max(0, summary["totals"].get("ship_runs", 0) - 1),
            "written": written,
        }
    if final is not None:
        out["final"] = final
        if events and final:
            out["rewrite"] = out["written"] * 100 // final
    if factory is not None:
        reviews = factory["reviews"]
        out.update(
            {
                "rounds": factory["rounds"],
                "changes": sum(r["changes"] for r in reviews.values()),
                "escalate": int(factory["decision"] == "ESCALATE"),
                "blocking": factory["blocking"],
                "defaults": factory["defaults"],
                "defaults_open": factory["defaults_open"],
                "reviews": reviews,
            }
        )
        if "defaults_settled" in factory:
            out["defaults_settled"] = factory["defaults_settled"]
        if "gate_fail" in factory:
            out["gate_fail"] = factory["gate_fail"]
    return out


def happy(
    events: list[dict],
    summary: dict,
    factory: dict | None,
    tier: int,
    done: dict,
    review_fixed: int = 0,
    landed: str | None = None,
) -> dict:
    """Per stage, whether it went through first time: `yes`, `no`, or `unknown` for a stage
    the transcripts never saw open. `done` is `rework()`'s result. Strict: one failed check is a
    `no`; rates over many changes absorb the odd flaky test. Ship alone can also be `fixed`: run
    more than once with no revise reply, and its findings.md holds `review_fixed` findings marked
    `fixed`, so it stopped for what its own review found, which is the review working, not a
    miss. `first` counts it with `yes`. A change `landed` by the factory has ship and close marked
    `auto` when its gate passed itself, `autopilot` when autopilot landed it, neither of which a
    rate counts, else by the landing's own replies."""
    seen = {s for s, v in summary["stages"].items() if v.get("segments")}
    walked = [w for w in _walk(events) if w[1] != "spike"]
    revised = _revised(walked)
    checks = [e["ok"] for e, _, _ in walked if e["kind"] == "check"]
    if factory is not None:
        build = (
            factory["rounds"] == 1
            and not any(r["changes"] for r in factory["reviews"].values())
            and factory["decision"] == "READY"
            and not factory["blocking"]
        )
    else:
        exits = sum(1 for e, _, _ in walked if e["kind"] == "plan" and e["action"] == "exit")
        build = exits <= 1 and (not checks or checks[0])
    design = summary["stages"].get("design") or {}
    rules = {
        "intent": "sdlc:intent" not in revised,
        "design": not revised & set(SPEC_SKILLS)
        and not done.get("spec_edits")
        and design.get("segments") == 1,
        "build": build,
        "test": not any(e["kind"] == "check" and not e["ok"] for e, s, _ in walked if s == "test"),
        "ship": summary["totals"].get("ship_runs") == 1 and "sdlc:ship" not in revised,
        "close": sum(1 for e in events if e["kind"] == "skill" and e["name"] == "sdlc:close") == 1,
    }
    ship_fixed = (
        summary["totals"].get("ship_runs", 0) > 1
        and "sdlc:ship" not in revised
        and review_fixed > 0
    )
    if landed:
        rules["ship"] = rules["close"] = "sdlc-factory:land" not in revised
    out: dict = {}
    for stage in HAPPY_STAGES:
        if stage == "design" and tier < 2:
            continue
        if landed in ("auto", "autopilot") and stage in ("ship", "close"):
            out[stage] = landed
            continue
        mark = "yes" if rules[stage] else "fixed" if stage == "ship" and ship_fixed else "no"
        out[stage] = mark if stage in seen or (landed and stage == "close") else "unknown"
    out["first"] = sum(1 for v in out.values() if v in ("yes", "fixed"))
    out["of"] = sum(1 for v in out.values() if v in ("yes", "fixed", "no"))
    return out


def spike(events: list[dict], summary: dict, seeded: list[dict] | None = None) -> dict | None:
    """What the change's spikes cost, apart from everything else; None when it had none. With
    `seeded`, the rows of the spikes run on its seed before it existed (584 R16), their `seed*`
    keys after its own (`_seed_keys()`)."""
    s = summary["stages"].get("spike")
    own = None
    if s and s.get("segments"):
        edits = [e for e, stage, _ in _walk(events) if stage == "spike" and e["kind"] == "edit"]
        own = {
            "segments": s["segments"],
            "elapsed": _minutes(s["elapsed"]),
            "agent": _minutes(s["agent"]),
            **{k: s[k] for k in TOKEN_KEYS.values()},
            "edits": len(edits),
            "lines": sum(e["added"] + e["removed"] for e in edits),
        }
    if not seeded:
        return own
    return {**(own or {}), **_seed_keys(seeded)}


# A seed's spike's figures (`branch_figures()`), summed onto `Sdlc-Spike` as `seed_<key>`.
SEED_SUMS = ("elapsed", "agent", *TOKEN_KEYS.values())


def _seed_keys(rows: list[dict]) -> dict:
    """`seed` (the rows), `seed_kept` (those kept), then each of `SEED_SUMS` summed over the rows
    with figures, all left out when none has any."""
    out = {"seed": len(rows), "seed_kept": sum(1 for r in rows if r.get("kept") is True)}
    figured = [r["figures"] for r in rows if isinstance(r.get("figures"), dict)]
    if figured:
        for key in SEED_SUMS:
            out[f"seed_{key}"] = sum(f.get(key) or 0 for f in figured)
    return out


def branch_figures(dirs: list[Path], branch: str, since: str) -> dict | None:
    """One spike's figures (584 R13), from every session in `dirs`: the entries on `branch` at or
    after `since` (an ISO time), whatever branch the session started on, and the agents the counted
    entries started (`_agent_transcripts()`: a sub-agent by its `.meta.json`'s `toolUseId`, a
    workflow's by its launch's `runId`), all of theirs. `sessions` counted, `elapsed` (each
    session's first counted entry to its last) and `agent` (its turns, and each agent's span, so
    agents side by side add up to more than the clock) in minutes, and the tokens, each message
    once. None when no entry is on the branch since then. A lower bound: what the
    session did before it moved onto the branch, or after it left, is the base branch's."""
    start = datetime.fromisoformat(since.replace("Z", "+00:00"))
    sessions, elapsed, agent = 0, 0.0, 0.0
    tokens = dict.fromkeys(TOKEN_KEYS.values(), 0)

    def add(msg: dict, seen: set) -> None:
        if isinstance(msg.get("usage"), dict) and msg.get("id") not in seen:
            seen.add(msg.get("id"))
            for k, v in _usage(msg).items():
                tokens[k] += v

    for folder in dirs:
        for path in sorted(folder.glob("*.jsonl")):
            counted = [
                e for e in _lines(path) or []
                if e.get("gitBranch") == branch and (ts := _ts(e)) is not None and ts >= start
            ]  # fmt: skip
            if not counted:
                continue
            sessions += 1
            stamps = [_ts(e) for e in counted]
            elapsed += (stamps[-1] - stamps[0]).total_seconds()
            seen: set = set()
            started: set[str] = set()
            for e in counted:
                msg = e.get("message") if isinstance(e.get("message"), dict) else {}
                if e.get("type") == "system" and e.get("subtype") == "turn_duration":
                    ms = e.get("durationMs")
                    agent += ms / 1000 if isinstance(ms, int) else 0
                if e.get("type") != "assistant":
                    continue
                add(msg, seen)
                content = msg.get("content")
                for block in content if isinstance(content, list) else []:
                    if isinstance(block, dict) and block.get("type") == "tool_use":
                        started.add(str(block.get("id")))
            for sub in _agent_transcripts(folder / path.stem, counted, started):
                entries = _lines(sub) or []
                times = [t for t in (_ts(e) for e in entries) if t]
                if times:
                    agent += (times[-1] - times[0]).total_seconds()
                inner: set = set()
                for e in entries:
                    if e.get("type") == "assistant" and isinstance(e.get("message"), dict):
                        add(e["message"], inner)
    if not sessions:
        return None
    return {"sessions": sessions, "elapsed": _minutes(elapsed), "agent": _minutes(agent), **tokens}


# ---------------------------------------------------------------- trailers


def _word(value: str) -> str:
    """A name safe in a trailer: no spaces, slashes or tildes, so no path can hide in one."""
    return re.sub(r"[^A-Za-z0-9_.:,-]", "-", str(value))


def _model_word(value: str) -> str:
    """A model's name safe as a role field's value: no `:` (which `_value()` would read as a
    pair), no space, slash or tilde."""
    return re.sub(r"[^A-Za-z0-9_.-]", "-", str(value))


def _pairs(values: dict) -> str:
    return " ".join(f"{k}={v}" for k, v in values.items())


# The steps `Sdlc-Use` names first, in this order: a copy of `retro.WAIT_STEPS`, pinned.
USE_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")


def use_trailers(by_step: dict) -> list[str]:
    """`Sdlc-Use` lines from `run_records.use_by_step()`' sums (360 R11): one a step, in
    `USE_STEPS` order then the rest by name, whole numbers, `peak_mb` only when known."""
    order = [*(s for s in USE_STEPS if s in by_step), *sorted(set(by_step) - set(USE_STEPS))]
    lines = []
    for step in order:
        s = by_step[step]
        fields = {"runs": s["runs"], "wall": round(s["wall"]), "cpu": round(s["cpu"]),
                  "share": round(s["share_s"]), "slots": round(s["slots_s"])}  # fmt: skip
        if s.get("peak_kb") is not None:
            fields["peak_mb"] = s["peak_kb"] // 1024
        lines.append(f"Sdlc-Use: {_word(step)} {_pairs(fields)}")
    return lines


# The common spellings of one architecture, made one so a machine read two ways has one class.
ARCH_NAMES = {"amd64": "x86_64", "aarch64": "arm64"}


def arch_word(raw: str | None) -> str | None:
    """`platform.machine()`'s word as `Sdlc-Machine` writes it (372 R3): lowercased, its common
    spellings made one, safe in a trailer (`_word()`) and cut at 16 characters; None for none."""
    if not raw or not str(raw).strip():
        return None
    word = str(raw).strip().lower()
    return _word(ARCH_NAMES.get(word, word))[:16]


def _power_of_two(value: int) -> int:
    """`value` rounded to the nearest power of two, at least 1."""
    if value <= 1:
        return 1
    low = 1 << (int(value).bit_length() - 1)
    return low * 2 if value - low > low * 2 - value else low


def machine_class(cores: int, mem_gb: int, arch: str) -> str:
    """A machine's class (372 R2): the first 8 hex digits of the SHA-256 of its cores, its memory
    rounded to the nearest power of two (so two readings a few hundred MB apart agree) and its
    arch. It hashes only what the line already says, so it says no more."""
    said = f"cores={cores} mem={_power_of_two(mem_gb)} arch={arch_word(arch)}"
    return hashlib.sha256(said.encode("utf-8")).hexdigest()[:8]


def machine_trailer(facts: dict) -> str | None:
    """The `Sdlc-Machine` line (372 R1): the facts read, in order, a missing one left out and never
    written as 0, and `class` only when all three are known; None with none known."""
    arch = arch_word(facts.get("arch"))
    fields = {k: v for k, v in (("cores", facts.get("cores")), ("mem_gb", facts.get("mem_gb")),
                                ("arch", arch)) if v is not None}  # fmt: skip
    if not fields:
        return None
    if len(fields) == 3:
        fields["class"] = machine_class(fields["cores"], fields["mem_gb"], arch)
    return f"Sdlc-Machine: {_pairs(fields)}"


def trailers(summary: dict) -> list[str]:
    """The summary as `Sdlc-*` trailer lines: minutes and token counts as whole numbers."""
    clocks = ("elapsed", "agent", "response", "away", "blocked")
    head = {k: _minutes(v) if k in clocks else v for k, v in summary["totals"].items()}
    lines = [
        f"Sdlc-Mode: {_word(summary['mode'])}",
        f"Sdlc-Coverage: {_word_text(summary['coverage'])}",
        f"Sdlc-Totals: {_pairs(head)}",
    ]
    for name, s in summary["stages"].items():
        response = s["response"]
        fields = {
            "segments": s["segments"],
            "elapsed": _minutes(s["elapsed"]),
            "agent": _minutes(s["agent"]),
            "response": _minutes(sum(response)),
            "response_median": _minutes(statistics.median(response)) if response else 0,
            "away": _minutes(s["away"]),
            "blocked": _minutes(s["blocked"]),
            "gate": s["gate"],
            "question": s["question"],
            "extra": s["extra"],
            "prompts": s["prompts"],
            "reply": ",".join(s["reply"]) or "-",
            "checks": s["checks"],
            "checks_failed": s["checks_failed"],
            "edits": ",".join(f"{k}:{v}" for k, v in sorted(s["edits"].items())) or "-",
            "words": s["words"],
            **{k: s[k] for k in TOKEN_KEYS.values()},
        }
        lines.append(f"Sdlc-Stage: {name} {_pairs(fields)}")
    for role, r in sorted(summary["roles"].items()):
        fields = {"runs": r["runs"], "agent": _minutes(r["agent"])}
        fields.update({k: r[k] for k in TOKEN_KEYS.values()})
        models = sorted({_model_word(m) for m in r.get("models") or () if str(m).strip()})
        if models:
            fields["model"] = ",".join(models)
        fields.update(r.get("behaviour") or {})
        lines.append(f"Sdlc-Role: {_word(role)} {_pairs(fields)}")
    for role, r in sorted(summary["roles"].items()):
        if r.get("calls"):
            called = {_word(n): v for n, v in sorted(r["calls"].items())}
            lines.append(f"Sdlc-Calls: {_word(role)} {_pairs(called)}")
    for name, p in sorted((summary.get("prompts") or {}).items()):
        lines.append(f"Sdlc-Prompt: {_word(name)} {_pairs(p)}")
    for name, t in sorted((summary.get("tools") or {}).items()):
        lines.append(f"Sdlc-Tool: {_word(name)} {_pairs(t)}")
    for name, s in summary["stages"].items():
        fields = {**s["kinds"], "harness": s["harness"], "command": s["command"]}
        if any(fields.values()):
            lines.append(f"Sdlc-Extra: {name} {_pairs(fields)}")
    for skill, n in sorted((summary.get("skills") or {}).items()):
        lines.append(f"Sdlc-Skill: {_word(skill)} runs={n}")
    for skill, n in sorted((summary.get("after_gate") or {}).items()):
        lines.append(f"Sdlc-AfterGate: {_word(skill)} stops={n}")
    for dep, seconds in sorted(summary["blocked"].items()):
        lines.append(f"Sdlc-Blocked: {_word(dep)} minutes={_minutes(seconds)}")
    # The stages run outside their skill, whenever the transcripts were read (428).
    if "by_hand" in summary and not str(summary.get("coverage", "")).startswith("none"):
        lines.append(f"Sdlc-ByHand: stages={','.join(summary['by_hand']) or 'none'}")
    return lines


LEAD_PARTS = ("queued", "agents", "idle", "ready_wait", "landing")
# How a landing was gated, `Sdlc-Landed`'s `gate=` (484 R11): the factory's `landing.GATE_KINDS`,
# pinned to it by `tests/test_land_question.py`.
LANDED_GATES = ("full", "reused", "rest", "train", "pr", "none")
# What made a landing ask, `Sdlc-Landed`'s `signals=` (817 R8): the factory's
# `landing.SIGNAL_KINDS`, pinned to it by `tests/test_land_question.py`.
LANDED_SIGNALS = (
    "sensitive", "irreversible", "issue", "ci", "behind", "impact", "escalated", "open", "finding",
    "assumed", "settled", "resolved", "unbuilt", "unreviewed", "auto_off", "undone", "checks",
    "person", "shown", "cases", "probe", "deploy", "commands", "nits", "held", "unread",
)  # fmt: skip


def landed_signals(landed: dict | None) -> list[str] | None:
    """The signal kinds a landing recorded on its `Sdlc-Landed` line (`landed`, as
    `parse_trailers()` reads it), in the order written; `[]` for `signals=none`; None, unrecorded,
    for a line without the field, for `unknown`, or for any word outside `LANDED_SIGNALS`."""
    value = (landed or {}).get("signals") if isinstance(landed, dict) else None
    if not isinstance(value, str) or value == "unknown":
        return None
    if value == "none":
        return []
    kinds = value.split(",")
    return kinds if all(k in LANDED_SIGNALS for k in kinds) else None


def lead_time(
    opened: datetime,
    closed: datetime,
    first: datetime | None,
    ready: datetime | None,
    landing: datetime | None,
    intervals: list[tuple[datetime, datetime]],
) -> dict:
    """A change's lead time in seconds, `opened` to `closed`, and the parts of it the marks know
    (`LEAD_PARTS`): any of `first`, `ready` and `landing` may be None, and a part that needs one
    is left out, never 0. Marks out of order (`first` before `opened` excepted, which starts the
    clock at `opened`: the session that ran `new` began before it) keep `lead` alone; `opened`
    after `closed` gives nothing. The parts present with all three marks sum to `lead`."""
    if opened > closed:
        return {}
    out = {"lead": (closed - opened).total_seconds()}
    if first is not None and first < opened:
        first = opened
    marks = [m for m in (opened, first, ready, landing, closed) if m is not None]
    if any(a > b for a, b in zip(marks, marks[1:], strict=False)):
        return out
    if first is not None and ready is not None:
        merged: list[list[datetime]] = []
        for start, end in sorted((max(s, first), min(e, ready)) for s, e in intervals):
            if start >= end:
                continue
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        agents = sum((e - s).total_seconds() for s, e in merged)
        out["queued"] = (first - opened).total_seconds()
        out["agents"] = agents
        out["idle"] = (ready - first).total_seconds() - agents
    if ready is not None:
        out["ready_wait"] = ((landing or closed) - ready).total_seconds()
    if landing is not None:
        out["landing"] = (closed - landing).total_seconds()
    return out


# What a ready change waits on (308, 343, 359), in the order an instant two of the timed ones hold
# is given: its acceptance checks run before ready, the person asked, a train under way, a step
# waiting for the machine's slots (`pool`) and for memory (`memory`); then the hand gate running
# and its slot wait (untimed); then a change it depends on not yet closed and the time since it
# was handed back (518, timed, but claimed only from what the ones before them leave); and the
# rest. The machine's two come after the causes before them, so those keep every instant they
# claimed before 359, and the late two after the untimed ones, so every older cause keeps its
# seconds on the same records.
READY_CAUSES = (
    "checks", "asked", "train", "pool", "memory", "gate", "slot", "depends", "handed", "rest",
)  # fmt: skip
READY_TIMED = ("checks", "asked", "train", "pool", "memory")
READY_LATE = ("depends", "handed")


def _union(spans) -> list[list[datetime]]:
    """`spans` merged where they touch or overlap, in order; an empty span is dropped."""
    merged: list[list[datetime]] = []
    for s, e in sorted(spans):
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        elif s < e:
            merged.append([s, e])
    return merged


def _length(spans) -> float:
    return sum((e - s).total_seconds() for s, e in spans)


def _claim(
    start: datetime,
    end: datetime,
    timed: dict[str, list[tuple[datetime, datetime]]],
    causes: tuple[str, ...],
    taken: list[list[datetime]],
) -> dict[str, float]:
    """Each of `causes`' `timed` intervals clipped to `start`..`end`, in seconds, an instant counted
    once, for the first cause that holds it; `taken` (merged spans no cause may claim) grows by
    what each cause takes."""
    out = {}
    for cause in causes:
        mine = _union(
            (max(s, start), min(e, end)) for s, e in timed.get(cause) or [] if s < end and e > start
        )
        both = _union([*taken, *mine])
        out[cause] = _length(both) - _length(taken)
        taken[:] = both
    return out


def ready_split(
    ready: datetime,
    end: datetime,
    timed: dict[str, list[tuple[datetime, datetime]]],
    slot: float,
    gate: float = 0.0,
) -> dict[str, float]:
    """`ready_wait`, `ready` to `end`, in seconds by cause (`READY_CAUSES`): each of `timed`'s
    `READY_TIMED` intervals clipped to the window, an instant counted once, for the first cause
    that holds it; `gate` and then `slot`, untimed seconds, each capped at what is left; then each
    of `READY_LATE` that `timed` holds (518), its intervals on the instants none of the timed ones
    took, capped at what is left after those before it, and a late cause `timed` doesn't hold
    left out, never 0; and `rest`, the remainder, so they add up to `end - ready` exactly."""
    late = tuple(c for c in READY_LATE if c in timed)
    out = dict.fromkeys((c for c in READY_CAUSES if c not in READY_LATE or c in late), 0.0)
    taken: list[list[datetime]] = []
    out.update(_claim(ready, end, timed, READY_TIMED, taken))
    left = max(0.0, (end - ready).total_seconds()) - sum(out[c] for c in READY_TIMED)
    for cause, seconds in (("gate", gate), ("slot", slot)):
        out[cause] = min(max(0.0, float(seconds)), left)
        left -= out[cause]
    for cause, seconds in _claim(ready, end, timed, late, taken).items():
        out[cause] = min(seconds, max(0.0, left))
        left -= out[cause]
    out["rest"] = left
    return out


# What a factory change's idle time went on (343, 359, 692), in the order an instant two of the
# timed ones hold is given: the run waiting on an answer (a blocking decision, a direction, a
# reask's yes), the person in a dialog, a step waiting for the machine's slots and for memory; then
# a round's gate running and its slot wait (untimed); then the change held on another (timed, but
# claimed only from what the ones before it leave) and a step owed that nothing took; and the rest.
IDLE_CAUSES = ("decide", "asked", "pool", "memory", "gate", "slot", "hold", "stall", "rest")
IDLE_TIMED = ("decide", "asked", "pool", "memory")


def _without(spans, out) -> list[list[datetime]]:
    """`spans`, merged, less every instant `out` holds."""
    left = []
    cut = _union((a, b) for a, b in out)
    for s, e in _union((a, b) for a, b in spans):
        for cs, ce in cut:
            if ce <= s or cs >= e:
                continue
            if cs > s:
                left.append([s, cs])
            s = max(s, ce)
        if s < e:
            left.append([s, e])
    return left


def idle_split(
    first: datetime,
    ready: datetime,
    intervals: list[tuple[datetime, datetime]],
    timed: dict[str, list[tuple[datetime, datetime]]],
    gate: float,
    slot: float,
    stall_after: float | None = None,
    busy=(),
) -> dict[str, float]:
    """`lead_time()`'s `idle`, for the same `first`, `ready` and `intervals`, in seconds by cause
    (`IDLE_CAUSES`): `timed`'s `IDLE_TIMED` intervals clipped to `first`..`ready` with the
    agents' union taken out, an instant counted once, for the first cause that holds it; `gate`
    and then `slot`, untimed seconds, each capped at what is left; `hold`, `timed`'s on the
    instants none of those took, capped at what is left, and left out when `timed` holds none;
    `stall`, with `stall_after` seconds and `intervals`, each gap between the agents' runs still
    longer than `stall_after` once every claimed instant and `busy`'s spans (the gates' and
    checks' runs) are out, counted whole less them and capped at what is left, and left out
    without either; and `rest`, the remainder, so they add up to `idle` exactly."""
    agents = _union((max(s, first), min(e, ready)) for s, e in intervals)
    late = ("hold",) if "hold" in timed else ()
    stalls = stall_after is not None and bool(agents)
    kept = (*late, *(("stall",) if stalls else ()))
    out = dict.fromkeys((c for c in IDLE_CAUSES if c not in ("hold", "stall") or c in kept), 0.0)
    gaps = _without([(first, ready)], agents)
    left = max(0.0, (ready - first).total_seconds() - _length(agents))
    taken = [list(s) for s in agents]
    out.update(_claim(first, ready, timed, IDLE_TIMED, taken))
    left -= sum(out[c] for c in IDLE_TIMED)
    for cause, seconds in (("gate", gate), ("slot", slot)):
        out[cause] = min(max(0.0, float(seconds)), left)
        left -= out[cause]
    for cause, seconds in _claim(first, ready, timed, late, taken).items():
        out[cause] = min(seconds, max(0.0, left))
        left -= out[cause]
    if stalls:
        out_of = [*taken, *busy]
        found = [piece for gap in gaps if _length(piece := _without([gap], out_of)) > stall_after]
        out["stall"] = min(sum(_length(p) for p in found), max(0.0, left))
        left -= out["stall"]
    out["rest"] = left
    return out


def _cause_fields(total: int, split: dict, prefix: str, causes: tuple[str, ...]) -> dict:
    """`split`'s seconds as whole-minute fields `<prefix><cause>`, rounded cumulatively, each the
    minutes its running total adds, so rounding each on its own can never make them overrun
    `total`; the last cause gets the minutes the others leave, so they add up to `total`. A cause
    `split` doesn't hold, a split made before it was one (359's `pool` and `memory`), has no
    field."""
    fields, running, before = {}, 0.0, 0
    for c in causes[:-1]:
        if c not in split:
            continue
        running += split.get(c) or 0
        fields[f"{prefix}{c}"] = _minutes(running) - before
        before = _minutes(running)
    fields[f"{prefix}{causes[-1]}"] = max(0, total - before)
    return fields


def lead_trailer(
    lead: dict, source: str, split: dict | None = None, idle: dict | None = None
) -> str:
    """`lead_time()`'s parts as the `Sdlc-Lead` line: whole minutes and a source word only. With
    `idle_split()`'s `idle` and an `idle` part, its `idle_<cause>` fields follow `idle=` (343,
    359); with `ready_split()`'s `split` and a `ready_wait`, its `wait_<cause>` fields follow
    `ready_wait=`. In each, the last field is the minutes the others leave, so they add up to
    their part."""
    fields = {k: _minutes(lead[k]) for k in ("lead", *LEAD_PARTS) if k in lead}
    for part, given, prefix, causes in (
        ("idle", idle, "idle_", IDLE_CAUSES),
        ("ready_wait", split, "wait_", READY_CAUSES),
    ):
        if given is None or part not in fields:
            continue
        added = _cause_fields(fields[part], given, prefix, causes)
        keys = list(fields)
        at = keys.index(part) + 1
        fields = {k: fields[k] for k in keys[:at]} | added | {k: fields[k] for k in keys[at:]}
    return f"Sdlc-Lead: {_pairs(fields)} source={_word(source)}"


# The longest a value of `Sdlc-Runtime` may be: a version or a model's name, never a sentence.
RUNTIME_CAP = 64


def runtime_trailer(events: list[dict], role_models, plugin: str | None) -> str | None:
    """What the change ran on as the `Sdlc-Runtime` line: the Claude Code versions and models of
    its `runtime` events, the factory roles' models (`role_models`, from `runs/costs.jsonl`) and
    the plugin's version, each part sorted, deduplicated and a word; a part not known is left out,
    and None when none is. Every value is `_model_word()`: a `,` would split it, a `:` make it a
    pair; and each is cut at `RUNTIME_CAP` characters, so an odd transcript value makes no very
    long line."""

    def words(values) -> str:
        found = {_model_word(v.strip())[:RUNTIME_CAP] for v in values if str(v).strip()}
        return ",".join(sorted(found))

    ran = [e for e in events if e.get("kind") == "runtime"]
    parts = {
        "claude": words(str(e["claude"]) for e in ran if "claude" in e),
        "models": words([*(str(e["model"]) for e in ran if "model" in e),
                         *(str(m) for m in role_models or () if m)]),
        "plugin": words([str(plugin)] if plugin else []),
    }  # fmt: skip
    fields = {k: v for k, v in parts.items() if v}
    return f"Sdlc-Runtime: {_pairs(fields)}" if fields else None


# A requirement item in a spec's `## Requirements`: after an optional list marker and `**`,
# `R<n>.`, `R<n>:` or `R<n>)`; with none, a top-level `<n>.` item.
REQ_ITEM_RE = re.compile(r"^\s*(?:[-*+]\s+)?(?:\*\*)?R(\d+)[.:)]")
REQ_PLAIN_RE = re.compile(r"^(\d+)\.\s")
# An indented id with no list marker, which in a plain list is an item's own wrapped text.
REQ_WRAPPED_RE = re.compile(r"^\s+(?:\*\*)?R\d+[.:)]")
# An id named as a whole word, never `R1-ish` or `XR1`.
REQ_WORD_RE = re.compile(r"(?<![\w-])R\d+(?![\w-])")


def requirements(text: str) -> dict[str, str]:
    """A spec's requirements in order, `{id: text}`, from its `## Requirements` section alone, up
    to the next `## ` heading: each item's line, from its marker on, and the indented lines that
    continue it, whitespace collapsed. `R<n>` items when there are any, else each top-level
    `<n>.` item as `R<n>`; `{}` with no section. After the first `<n>.` item, an indented id with
    no list marker is no `R<n>` item, the factory's `_plain_section()` rule (546 R18)."""
    lines = text.splitlines()
    try:
        start = next(i for i, line in enumerate(lines) if line.strip() == "## Requirements")
    except StopIteration:
        return {}
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    section = lines[start + 1 : end]

    def items(regex: re.Pattern) -> dict[str, str]:
        found: dict[str, list[str]] = {}
        current = None
        for line in section:
            m = regex.match(line)
            if m:
                current = f"R{m.group(1)}"
                body = line.strip()
                body = re.sub(r"^[-*+]\s+", "", body).removeprefix("**")
                found.setdefault(current, []).append(body)
            elif current and (not line.strip() or line[:1].isspace()):
                found[current].append(line)
            else:
                current = None
        return {k: " ".join(" ".join(v).split()) for k, v in found.items()}

    first = next((i for i, x in enumerate(section) if REQ_PLAIN_RE.match(x)), len(section))
    named = any(
        REQ_ITEM_RE.match(x) and not (i > first and REQ_WRAPPED_RE.match(x))
        for i, x in enumerate(section)
    )
    return items(REQ_ITEM_RE if named else REQ_PLAIN_RE)


def _drift(draft: str, spec: str) -> int:
    """The lines added plus the lines removed in a line diff of `draft` against `spec`."""
    diff = list(difflib.unified_diff(draft.splitlines(), spec.splitlines(), lineterm=""))
    return sum(1 for line in diff[2:] if line[:1] in "+-")


def spec_line(
    spec: str | None, counts: dict | None, tier: int, plan: bool | None = None
) -> str | None:
    """The `Sdlc-Spec` line of a Tier 2 change, from its committed `spec.md` and
    `run_records.spec_counts()`' result: `requirements=` and `model=` always, every other
    field only when it can be known, never written as 0 in its place, and last `plan=1|0` when
    `plan` says whether a written `plan.md` landed (597). None for any other tier, or with no
    spec. Numbers, model words and `R<n>` ids only: the spec's text and a decision's reasons are
    read only to count."""
    if tier != 2 or not isinstance(spec, str):
        return None
    tail = "" if plan is None else f" plan={int(bool(plan))}"
    landed = requirements(spec)
    writer = bool(counts and counts.get("writer"))
    models = sorted({_model_word(m) for m in (counts or {}).get("models") or () if str(m).strip()})
    fields: dict = {
        "requirements": len(landed),
        "model": ",".join(models) if models else "unknown" if writer else "hand",
    }
    if not counts:
        return f"Sdlc-Spec: {_pairs(fields)}{tail}"
    if counts.get("revisions") is not None:
        fields["revisions"] = counts["revisions"]
    draft = counts.get("draft")
    approved = requirements(draft) if isinstance(draft, str) else {}
    if isinstance(draft, str):
        fields["drift"] = _drift(draft, spec)
        changed = {k for k in approved.keys() | landed.keys() if approved.get(k) != landed.get(k)}
        fields["drift_reqs"] = len(changed)
        if changed:
            fields["drift_ids"] = ",".join(sorted(changed, key=lambda k: int(k[1:])))
    decisions = counts.get("decisions") or []
    if decisions:
        ids = approved.keys() | landed.keys()
        fields["untestable"] = len(counts.get("untestable") or [])
        escalating = [d for d in decisions if d.get("escalate")]
        cited = {
            d.get("rel") for d in escalating if ids & set(REQ_WORD_RE.findall(d.get("said") or ""))
        }
        restarts = counts.get("restarts") or []
        fields["escalations"] = len(escalating)
        fields["escalations_cited"] = len(cited)
        fields["restarts"] = len(restarts)
        fields["restarts_cited"] = sum(1 for archive in restarts if archive in cited)
    return f"Sdlc-Spec: {_pairs(fields)}{tail}"


def landed_unreviewed(summary: dict, tip: dict | None) -> None:
    """`unreviewed=` from the branch tip's `Sdlc-Landed` set on `summary`'s totals, as a count or
    `unknown`: only for a change a landing made, whose tip has the field. Anything else is left
    out, never guessed: measuring never refuses."""
    landed = (tip or {}).get("landed")
    if not isinstance(landed, dict) or landed.get("by") not in ("auto", "person", "autopilot"):
        return
    value = landed.get("unreviewed")
    if (isinstance(value, int) and value >= 0) or value == "unknown":
        summary["totals"]["unreviewed"] = value


def in_change_trailers(done: dict, first_time: dict, spiked: dict | None) -> list[str]:
    """`rework()`, `happy()` and `spike()` as their own `Sdlc-*` lines, after `trailers()`' and
    apart from them, so those stay exactly as they were."""
    fields = {k: v for k, v in done.items() if k != "reviews"}
    lines = [f"Sdlc-Rework: {_pairs(fields)}"] if fields else []
    for role, r in sorted((done.get("reviews") or {}).items()):
        lines.append(f"Sdlc-Review: {_word(role)} {_pairs(r)}")
    lines.append(f"Sdlc-Happy: {_pairs(first_time)}")
    if spiked:
        lines.append(f"Sdlc-Spike: {_pairs(spiked)}")
    return lines


def _word_text(value: str) -> str:
    """Coverage is a short phrase: kept readable, but never a path."""
    return re.sub(r"[/~\\]", "-", value)


def _value(raw: str) -> object:
    if raw.isdigit():
        return int(raw)
    if raw == "-":
        return None
    if ":" in raw and "," in raw or re.fullmatch(r"[a-z]+:\d+", raw):
        return {k: int(v) for k, v in (p.split(":", 1) for p in raw.split(","))}
    return raw


def parse_trailers(body: str | None) -> dict | None:
    """`Sdlc-*` trailers back into a dict, or None when a commit has none."""
    out: dict = {"stages": {}, "roles": {}, "blocked": {}}
    found = False
    for line in (body or "").splitlines():
        m = re.match(r"^Sdlc-([A-Za-z]+):\s*(.*)$", line.strip())
        if not m:
            continue
        found = True
        key, rest = m.group(1).lower(), m.group(2).strip()
        if key in ("mode", "coverage", "base", "origin"):
            out[key] = rest
            continue
        words = rest.split()
        name = words[0] if words and "=" not in words[0] else None
        fields = {}
        for word in words[1:] if name else words:
            k, _, v = word.partition("=")
            fields[k] = _value(v)
        if key == "stage" and name:
            if isinstance(fields.get("reply"), str):
                fields["reply"] = fields["reply"].split(",")
            out["stages"][name] = fields
        elif key == "role" and name:
            out["roles"][name] = fields
        elif key == "prompt" and name:
            out.setdefault("prompts", {})[name] = fields
        elif key == "tool" and name:
            out.setdefault("tools", {})[name] = fields
        elif key == "calls" and name:
            out.setdefault("calls", {})[name] = fields
        elif key == "extra" and name:
            out.setdefault("extra", {})[name] = fields
        elif key == "skill" and name:
            out.setdefault("skills", {})[name] = fields
        elif key == "use" and name:
            out.setdefault("use", {})[name] = fields
        elif key == "aftergate" and name:
            out.setdefault("after_gate", {})[name] = fields
        elif key == "blocked" and name:
            out["blocked"][name] = fields.get("minutes", 0)
        elif key == "byhand":
            stages = str(fields.get("stages") or "none")
            out["by_hand"] = [] if stages == "none" else stages.split(",")
        elif key == "review" and name:
            out.setdefault("reviews", {})[name] = fields
        elif key in ("fixes", "retired", "triaged") and name:
            out.setdefault(key, {})[name] = fields
        elif key == "machine":
            # The class is a hash, kept as written: `01234567` read as an int is another class.
            raw = [w.partition("=")[2] for w in words if w.startswith("class=")]
            out[key] = {**fields, **({"class": raw[-1]} if raw else {})}
        else:
            out[key] = fields
    return out if found else None
