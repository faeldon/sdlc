---
name: tune
description: Put each .sdlc/factory.toml setting (the panel, the rounds, each role's model and effort, the machine's slots, the landing's batch and moves) beside what the factory's own run records show, and propose edits to it behind one approval, committed through setup's own commit. Use when runs feel slow or costly, or a reviewer's findings are mostly dropped. Not for .sdlc/config.toml (/sdlc:setup tune), not for scoring the reviewers against escaped bugs (/sdlc-factory:eval), and never under autopilot or in an agent's session.
allowed-tools:
  - AskUserQuestion
  - Read
  - Edit
  - Grep
  - Glob
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tune *)'
disable-model-invocation: true
---

# Factory tune — the factory's settings beside what its runs show

**The goal: runs that spend on the reviews and models that catch faults, without weakening
review.** The figures are this repo's own, from its closed changes' run records. Run it from the
main checkout.

## Step 0 — Read (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tune
```

When the shell saves long output to a file, `Read` that file whole. `tune` exits 1, saying why,
when `.sdlc/factory.toml` won't parse: say so and stop.

- **A figure** has its `value` and the `n` changes it was taken over. One marked `unmeasured` says
  why: unknown, never zero. One marked `few` was taken over too few changes to act on.
- **`guards_review`**: changing this key can lighten a review or a landing check.
- **`note`**: a fact the value alone doesn't show. `max_runs` is worked out from `rounds` and
  `reviewers`, never set.
- **`core`**: the `.sdlc/config.toml` keys that most decide how a run goes (the gate each round
  and landing waits on, `review.sensitive`), each with the figures `sdlc.py tune` holds for it
  and whether one is `measured`; `/sdlc:setup tune` edits them, never this skill. Null, with
  `core_why` saying why, when `sdlc.py tune` couldn't be read.

## Step 1 — Draft

Read the figures and the files a proposal would touch (`factory.py config` shows each value as
the factory reads it, the factory's README what each key does). Each proposal cites its figure
and `n`. Nothing is proposed from a `few` row, or from a key whose `figures` are empty unless the
person asked about that key. Each proposal is one of:

1. **An edit to `.sdlc/factory.toml`** that works on its own, shown as its diff.
2. **A seed for code a setting needs**, printed as a `/sdlc:idea …` line the person types: never
   filed here.
3. **A gap in the plugin**, printed as a `/sdlc:bug …` line naming nothing about this repo.

**A proposal that would lighten a review** starts `lightens review:` and says what is no longer
checked, here and in the question's preview. Judge the effect, not the key: a cheaper model on the
approver reviews less; more `machine.slots` doesn't.

**With no edit to propose, print any seed and bug lines and Step 4's core line, say so and
stop**: it asks nothing and writes nothing. With an edit, ask the script what the commit would be:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tune --commit --check
```

It writes nothing. `<commit>` is `commit it as "<subject>"`, or, with `refusals`, `leave it
uncommitted (<refusal>)`, the first; with `land` `pr`, as `pr.md` says, which also covers Steps 3
and 4 there. Each `dirty` path is an uncommitted edit already there, which the commit carries too.

## Step 2 — WAIT for explicit approval

Ask:

> `Edit .sdlc/factory.toml as shown, then <commit>? (yes / change one / leave one out)`

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and the diff of
`.sdlc/factory.toml` with each `dirty` path's diff, each proposal that lightens a review starting
`lightens review:`, as the `preview` of each yes option. A preview past 40 lines keeps its
approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no
file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask the same
text, answers in parentheses, right after what the preview holds, and stop.

**Write nothing until the person says yes.** "Change one" redrafts that one, "leave one out" drops
it, and either asks again. Approval is for this diff only.

## Step 3 — Edit and commit

`Edit` `.sdlc/factory.toml` exactly as approved, then:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tune --commit
```

It commits that file alone, on the base branch in the main checkout, through `sdlc.py
setup-commit`. If it refuses, say what it printed: the edit stays in the file, and the next run's
`--check` shows it as `dirty`.

## Step 4 — Report

Give the commit's subject and short `sha`. Then print each `/sdlc:idea` and `/sdlc:bug` line from
Step 1. Every factory run reads the committed file from now on. End with `<keys> have figures in
sdlc.py tune: run /sdlc:setup tune to see them and propose values.`, naming each key in `core`
that is `measured`; with none, or `core` null, leave it out.

## Out of scope

- `.sdlc/config.toml`, the register, a change folder or any other file: `/sdlc:setup tune` tunes
  the core's keys.
- Filing a seed or a bug, pushing, or running under autopilot or in an agent's session.
