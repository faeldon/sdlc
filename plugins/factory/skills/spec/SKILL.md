---
name: spec
description: Have the factory's spec-writer agent draft a Tier 2 change's spec.md from its intent, show the draft, and after one approval write it and advance the change to stage design — the factory's stand-in for /sdlc:spec. Use from the change's own worktree, after /sdlc:intent, when the repo has sdlc-factory installed and you want an agent to draft the spec. Not for a Tier 1 change (its intent's Approach is the spec), not for one already past stage plan, and not for writing the spec by hand, which is /sdlc:spec.
argument-hint: "[NNN — the change; this worktree's]"
allowed-tools:
  - AskUserQuestion
  - Read
  - Write
  - Edit
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage *)'
disable-model-invocation: true
---

# Factory spec — an agent drafts the spec, a person approves it

Stage 2 of the change loop, with the drafting handed to the factory's `spec-writer` agent. The
person still decides: nothing is written until they have read the draft and said yes, exactly as
at `/sdlc:spec`. What changes is who writes the first draft.

The agent writes no file. It returns the spec's text, which `factory.py agent` files whole in the
change's `runs/`, never in `spec.md`; this skill shows it, waits, and has `factory.py write-spec`
copy it into `spec.md` after the yes, byte for byte, so a long draft is never typed out twice.

## Step 0 — The change (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for spec
```

`config` shows `.sdlc/factory.toml` as resolved: its `factory.models` table sets the agent's model
(`spec-writer = "opus"`) when the repo overrides it. `start` names the change folder and its tier and stage, and every refusal:
not this change's worktree, a Tier 1 change, a stage past `plan`. **If there are refusals, show
them and stop.** For a Tier 1 change, say its intent's Approach stands in for a spec, and that
`/sdlc-factory:build` can start from it. `start` also gives `base`, the branch the change lands
on, `behind`, how many of its commits the change lacks, `question`, Step 2's question, and
`notes`, where Step 1's design notes go: `path`, `exists` and `lines`.

With no refusals, bring the change up to date before the spec-writer reads it, with the call
`/sdlc-factory:build` makes:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
```

`fresh` runs `sdlc.py`'s own `base` in the change's worktree, and its `resolve` when the base
changed what the change's uncommitted work changes, so the spec is drafted against current code.
It is a write before this skill's WAIT, by a named exception to
confirm-before-writing, as ship's `base` is: it moves only the change's own branch, never stashes,
merges the base or forces, and prints the command that undoes it. Its `state`: `current`,
`fast-forwarded`, `rebased` or `resolved`, each with `from`, `head` and `undo`; or `refused`, with
the worktree as it was. A conflict git can't settle is aborted and refused, naming its files: the
person resolves it with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent.
**If `fresh` refuses, show its refusal and stop.**

## Step 1 — Draft it

**The design notes.** When the change was designed in discussion with the person beyond what its
intent says, `Write` the notes to `start`'s `notes.path` (`.sdlc/reports/notes.md` in the change's
worktree, which `start` made ignore itself) after `fresh` and before the spec-writer starts, in
prose: the decisions and why, the options turned down and why, examples, and the person's words
where they matter. Show them in the same turn, named as the supervisor's reading of the talk, not
the person's words. They are kept, ignored, in the change's worktree for its later spec runs (a
revision, a restart, an upgrade, a released hold), never committed, and close removes them with
the worktree. With `notes.exists`, they are there already: show them, and correct them only as
the person says. Writing them is a named write before this skill's WAIT, by a named exception to
confirm-before-writing, as the `decisions.md` revise line is: an ignored file in the change's own
worktree that decides nothing. A change with nothing discussed has none.

Start the spec-writer as a session of its own in the change's worktree, with `run_in_background`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec
```

Say `NNN-slug: spec-writer started`, and end the turn. When it exits, read its JSON: `to`, the
draft, `.sdlc/work/NNN-slug/runs/spec-draft.md`; `questions`, the open questions it resolved and
left, `.sdlc/work/NNN-slug/runs/spec-questions.md` (null when it gave none); `preamble`, anything
it wrote before the draft, which is no part of it; `preview`, the draft's `## Requirements`, cut to
40 lines, for the WAIT's dialog; `notes`, the design notes' path when the prompt named them, else
null: when it is set, show the notes' path and line count beside the draft at the WAIT; or
`problem`, a stop to report. Read both files.
Check the draft against `intent.md` before showing it: every `<...>` prompt replaced, requirements
numbered and each checkable, a **Contracts touched** line for each invariant the change comes near,
and no requirement whose only check is one only a person runs (a paid run, a deploy, a manual
pass, "review checks it", or what the process doc's *Checks only a person runs* lists): that
check belongs in **Verification**. If one of those four is missing, send it back once, to the same spec-writer, which keeps its draft in
context, and say so if the second draft still lacks it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --recheck
```

Show the person the draft, and the questions the agent resolved and left; and how far the change
was behind `base` (`behind`) and what `fresh` did: its state, `from` → `head` and its `undo`. A
question left for the person is theirs to answer now, or to leave open in the intent.

## Step 2 — WAIT for explicit approval

Ask `start`'s `question` literally, as printed; never word your own, nor copy the sample here.
The script words it, as it does the build WAIT's, so what the yes approves is the folder it names.
What it prints reads like this, the change's folder in place of `NNN-<slug>`:

> `Write this as .sdlc/work/NNN-<slug>/spec.md and advance the change to stage: design? (yes / revise a requirement)`

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and `agent`'s `preview`, as
printed as the `preview` of each yes option. A preview past 40 lines keeps its approving part and
ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet.
Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
refused is a no. If the tool is unavailable or refused, ask the same text, answers in parentheses,
right after what the preview holds, and stop.

**Do not write `spec.md` until the person says yes.** Approval is per-invocation, never standing.
`revise a requirement` is a new draft: the person's words go to the same spec-writer, and the
question is asked again on what it returns. Words never go in a command line: write them at the
end of the change's `decisions.md` (`Write` it with a `# Decisions` heading first when it doesn't
exist) as a ticked line, `- [x] R<n> (person, revise): <their words, as they gave them>`, `<n>`
one past the highest `R` there. It is the one write before this gate, by a named exception to
confirm-before-writing, as ship's `findings.md` is: it writes only the change's own uncommitted
folder, holds only the person's words, and decides nothing. Then, in the background, and back to
Step 1's reading when it exits:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --revise <R1>
```

## Step 3 — Write it

Copy the approved draft into `spec.md` and advance the change:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec <NNN> && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design
```

`write-spec` copies `runs/spec-draft.md` exactly as shown, and refuses, writing nothing, when there
is no draft, the change isn't a Tier 2 at `stage: plan`, or `spec.md` is no longer its scaffold.
**If it refuses, show why and stop.** Then strike the open questions the spec resolved in
`intent.md` with `Edit` (`- ~~Question?~~ Resolved: ...`), as `/sdlc:spec` does.

## Step 4 — Report and stop

Say the spec is written and the change is at `stage: design`. The next step is
**`/sdlc-factory:build NNN`**, where agents plan, build and review it behind one more approval, or
plan mode, to build it by hand. Commit nothing: `/sdlc:ship` makes the change's one commit.

## Out of scope

- Writing code or `plan.md`: that's `/sdlc-factory:build`, or plan mode.
- Tier 1 changes.
- Committing, pushing, or anything outside the change's folder.
