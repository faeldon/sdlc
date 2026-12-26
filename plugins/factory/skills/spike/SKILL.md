---
name: spike
description: Settle an open seed's question by trying, just before its spec — in this session, moved into a throwaway checkout of the base branch, it experiments (with ultracode's workflows when the person started the session with them), then appends what it showed to the seed's notes behind one approval and removes the checkout. Not on an open change (set its stage to spike there by hand), not in the supervisor's session (start a session of its own), and not for filing a seed (/sdlc:idea, /sdlc:bug).
argument-hint: "<register id> [the question to settle]"
allowed-tools:
  - Read
  - Edit(.sdlc/reports/spikes/*/findings.md)
  - AskUserQuestion
  - EnterWorktree
  - ExitWorktree
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike *)'
disable-model-invocation: true
---

# Factory spike — try it before the spec, and keep what it showed

Some questions about a seed are settled only by trying: whether a thing is possible at all, which of
two approaches holds up, how a Claude Code built-in behaves. The spec-writer only reads code, so a
question like that reaches the spec as a guess. A spike tries it first, in this session, in a
throwaway checkout of the base branch, and appends what it showed to the seed's notes, where the
spec-writer reads it once the seed is built.

This session is the spike's own. The person may have started it with `claude --effort ultracode`
to use workflows; that is their choice, and nothing here turns it on. Never run a spike from the
supervisor's session, whose context is for tracking its changes.

**The script does every write but the findings.** It makes and removes the checkout, appends to the
notes and records the cost. Nothing is committed or pushed, and the register is never edited.

## Step 0 — Where the spike stands (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config
```

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike <id>
```

`config` gives no key this skill reads; it is run so a broken `.sdlc/factory.toml` is said first.
`spike <id>` writes nothing and gives the spike's `state`:

- `none` or `open`: go on to Step 1, which makes it or picks it up.
- `ending`: an end began and stopped part way. Go straight to Step 5 with the `answer` it gives,
  `--end` for `keep` and `--end --discard` for `discard`, asking nothing: the person already
  answered.

A refusal is said as printed, and the skill stops.

## Step 1 — Make the checkout and move into it (mechanical)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike <id> --begin
```

It refuses, writing nothing, on an id that isn't an open seed, an open change taking it (whose own
`stage: spike` serves), a seed folder holding it, a checkout that isn't the main one on the base
branch, the register on GitHub issues, an agent's session or a live autopilot run. Each refusal is
said as printed, and the skill stops.

Otherwise it makes `.claude/worktrees/spike-<id>` on the branch `sdlc-spike/<id>` at the base
branch's tip, or with `resumed` true finds it standing, and prints the brief: `worktree`, `branch`,
`base`, `entry` (the seed's text), `notes` (the filed notes' `path`, and whether they `exist`),
`check`, `heading` (what the end appends under), `findings` (where Step 3 writes) and
`worktree_setup` (the base branch's setup command, which nothing has run). This is a named write
before the WAIT: a checkout of the base branch as it is, ignored, removed on every way out.

Then `EnterWorktree` with `path` set to the printed `worktree`. Read the seed's notes when they
exist, and the `entry`. The question to settle is the one after the id in the arguments; with none,
ask the person in plain words what the spike should settle, and wait for it.

## Step 2 — Try it

Do the work with Claude Code's own tools: read, edit and run in this checkout, start sub-agents or
workflows as the question needs. The skill prescribes no method. Four rules hold:

- Run the suite only through the spike's own check, which waits its turn in the machine's pool with
  every gate:

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike <id> --check
  ```

  Its output and exit are the base branch's `[commands] check`'s.
- Commit nothing and push nothing. The checkout is thrown away, uncommitted work with it.
- Writing a file here asks the person first, as any session does: the skill grants a write with no
  prompt only to the findings file, since a spike reads untrusted text and runs the suite.
- When `worktree_setup` is set and the work needs it, run it here, in this checkout.

## Step 3 — Write the findings

Draft them for the spec-writer, who will read them as evidence: the question; what was tried; what
it showed, with the commands and numbers that show it; and what was thrown away. Say what is
measured apart from what is inferred, and recommend nothing the person hasn't decided. Use `###`
headings or none: a `#` or `##` line outside a code fence would end the spike's section, and the
question refuses it.

Then `ExitWorktree` with `action: "keep"`, so this session is back in the main checkout, and
`Write` the findings to the printed `findings` path there, `Read` first when a file is already
there. Findings that are empty end the spike with nothing appended.

## Step 4 — WAIT for explicit approval

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike <id> --question
```

It prints the `question`, its `answers` and the `preview`: the section exactly as it will be
appended (its heading, the line saying whose word it is, then the findings), where the notes are,
the checkout and branch it removes, and how many uncommitted paths are thrown away. A refusal (no
spike open, or a heading in the findings) is said as printed: fix the findings and run it again.
Show the preview as text, then ask the one that fits:

- findings to append:
  > `Append these findings to <id>'s notes and remove the spike's checkout? (yes, append and clean up / edit the findings / not yet, keep working / no, throw them away)`
- no findings:
  > `End the spike on <id> with nothing appended, and remove its checkout? (yes, clean up / not yet, keep working)`

Ask it with `AskUserQuestion`: the `question` as printed, each answer in `answers` an option in that
order, labelled as written, `header` the skill's name, and `spike --question`'s `preview` as
printed as the `preview` of each yes option. A preview past 40 lines keeps its approving part and
ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet.
Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
refused is a no. If the tool is unavailable or refused, ask the same text, answers in parentheses,
right after what the preview holds, and stop.

- `edit the findings`, or a correction typed in Other: rewrite the findings file and ask again.
- `not yet, keep working`: `EnterWorktree` with the same `path`, and go back to Step 2.
- `no, throw them away`: Step 5 with `--discard`.

**Nothing is appended until the person says yes.** A yes is for the findings shown, and no other:
the end refuses findings changed since the question.

## Step 5 — End it, and report

The yes to findings runs the first; the no, and the yes with no findings, the second:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike <id> --end
```

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike <id> --end --discard
```

It appends the section to the seed's notes (`appended`), records the spike's cost (`row`: its
tokens and minutes from the transcripts on its branch, or `why` there are none), removes the
checkout with what it held, and deletes the branch. Say back what it printed. With `why` set, the
seed was taken or retired meanwhile: nothing was appended and no cost recorded, and the checkout is
gone all the same. With `person` set, the branch holds commits a spike never makes and is kept so
none is lost: say its `commits` and the person's step as printed, and stop; the end finishes when
it is run again after it. A refusal is said as printed.

## Out of scope

- A spike on an open change: `stage: spike` on that change, set by hand.
- Starting a session, or turning ultracode on: the person starts this one.
- Committing, pushing, or keeping the checkout: it is thrown away.
- Editing the register, or the notes beyond the one section the end appends.
