---
name: instruct
description: Record what the person says about the factory's queue (land 430 alone first, hold 431 until we've read 430's design) in the supervisor ledger — drafts the line's short name, its how-to-check words and the changes and seeds it names, and writes it only after one approval of the line as shown. Also renames, re-ranks or closes a line, or gives it new how-to-check words, each behind its own question; with no words, lists the open lines and writes nothing. Not for words about one running change (the session building it takes those as a direction), not for filing a seed (/sdlc:idea, /sdlc:bug), and never for holding, starting or stopping a run.
argument-hint: "[what you want of the queue, --rank S<n> <n|none>, --close S<n>, or nothing to list the open lines]"
allowed-tools:
  - Read
  - Write
  - AskUserQuestion
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
disable-model-invocation: true
---

# Factory instruct — what the person wants of the queue, as they approved it

An instruction is about the queue rather than one running change: *land 430 alone first*, *refactor
the deploy handling*. It is a line of the supervisor ledger, in the git common dir, where it
outlives any session. The supervisor picks what comes next by it, and `/sdlc:status` and the board
show it under *Your instructions*. A ranked line (1 at the top) is a focus item; one with no rank
is a standing instruction, applied as written.

The person's words are only part of a line. Its short name stands for them wherever room is short,
and its how-to-check words decide later whether it is met, so the person approves those too. This
file is the one place that says how a line is recorded: a supervisor told an instruction in plain
words follows it from Step 0, in its own session, and asks the same question.

**The script does every write to the ledger.** Never edit it, and never put the person's words, a
name or how-to-check words on a command line: they go in files the script reads.

## Step 0 — See the open lines (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
```

`config` gives no key this skill reads; it is run so a broken `.sdlc/factory.toml` is said first.
`instruct --list` gives the open lines, ranked first: each one's `id`, `name`, `words`, `rank`,
`names`, `check` and `clarified_from`, and any `problems` reading the ledger, which are said as
printed.

**With no words**, show the open lines, ranked first, each with its id, rank, name, words and
how-to-check words, and stop there: no question, and nothing written. With none open, say so. A
`stale` line names a change that was dropped: name the command that closes it,
`/sdlc-factory:instruct --close S<n>`.

## Step 1 — Draft the line, or the change to one

Decide what the words ask for, in this order:

- `--rank S<n> <n|none>` re-ranks that line, and `--close S<n>` ends it.
- Words that name an open line and ask to rename it, re-rank it, check it another way or end it are
  a change to that line. An id that is on no open line is said, and the skill stops.
- Anything else is a new line. When it could be either, ask which.

Take several instructions one at a time, each through its own question.

**For a new line**, draft:

- **Its name**: one line saying what it is for (*Land 430 alone*).
- **Its how-to-check words**: what shows whether it is met, from what the repo already has (a
  command, a file, a count `status` gives), or none when nothing does. Nothing runs them now.
- **Its rank**, only when the person gave one: never propose one unasked. When another open line
  holds that rank, say which. No other line is moved.
- **What it names**: the change numbers and seed ids in their words, or none.

**A clarified text.** A later session reads the line with none of this one's context. When the
person's words lean on what it can't see (*that one*, *as I said above*), draft a text beside them
that stands alone, for them to choose or not. Otherwise their words are recorded as given.

**For a change to a line**, only its rank, its how-to-check words and its name can change, and the
last two can be replaced or cleared. When another open line holds the new rank, say which; that line
isn't moved. For anything else, offer to close the line and record a new one, each behind its own
question.

## An effect that belongs to another step

The ledger records and reminds. The ledger line alone stops nothing, so when an instruction's
effect belongs to one of these, name the step, and have it recorded first:

- **A run that must wait** is a hold, `hold`: `/sdlc-factory:build <NNN>`, whose question offers one
  only when the change already waits on another (its `depends_on:`, or an overlap) and no builder
  has started on it. Otherwise record the line, and say that it stops nothing.
- **Words for a change being built** are a direction, `tell`, given in the session building it.
- **A seed that waits on another** is an `After:` line in the register, which `/sdlc:idea` or
  `/sdlc:bug` writes.

This skill runs none of them. In a session running the build skill, that skill records the hold or
the direction by its own rules (its `hold.md` and `words.md`), and then this one asks its question.
In any other session, name the step and stop, until the person says it is done or asks for the line
alone. When no step carries the effect (*hold 431 until we've read 430's design*), record the line
as it is.

## Step 2 — WAIT for explicit approval

Show the line exactly as it will be recorded, one line of the ledger to a question. A new line:

```
name: Land 430 alone
words: land 430 alone first
rank: 1
names: 430
check: `sdlc.py status` lists no other change landing with 430
clarified from: none
```

A part with nothing in it is shown as `none`. A change is shown as the line's id and name, then each
changed part as `<old> → <new>`; a close, as the line stands. Ask literally the one that fits:

- a new line, in the person's words:
  > `Record this instruction as shown? (yes / edit it / no)`
- a new line with a clarified text drafted beside them:
  > `Record this instruction, clarified or in your own words? (yes, clarified / yes, my own words / edit it / no)`
- a change to a line:
  > `Change <S<n>> as shown? (yes / edit it / no)`
- the end of a line, which you may propose but only the person decides:
  > `Close <S<n>> as shown? (yes / no)`

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and the line exactly as it
will be recorded (for a change, each changed part; for a close, the line as it stands) as the
`preview` of each yes option. For a clarified text each yes previews its own line: `yes, clarified`
has the clarified text as `words` and the person's own after `clarified from`, and `yes, my own
words` has theirs as `words`. A preview past 40 lines keeps its approving part and ends "… <k> more
lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a chosen
`yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or refused is a
no. If the tool is unavailable or refused, ask the same text, answers in parentheses, right after
what the preview holds, and stop.

`edit it` changes any part and asks again, as does a correction typed in Other. A bare yes typed to
the clarified question doesn't say which text: ask.

**Write nothing until the person says yes.** A yes is for the line shown, and no other.

## Step 3 — Write the files, run the command, and report

The files go in the main checkout: in a session in a change's worktree, that is the folder
`.claude/worktrees/` sits in. The script reads whatever they hold, so one left by a run that stopped
would be recorded unseen. `Read` a file that is already there before you `Write` over it.

**For a new line**, `Write` all four:

- `.sdlc/reports/instruction.md`: the words as approved, the person's own or the clarified text.
- `.sdlc/reports/instruction-check.md`: the how-to-check words.
- `.sdlc/reports/instruction-name.md`: the name.
- `.sdlc/reports/instruction-from.md`: the person's own words, only for `yes, clarified`.

Leave empty each file whose part the preview showed as `none`. Then run one of these, leaving out
`--rank` or `--names` when the line has none; the second only for `yes, clarified`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --rank <n> --names <ids>
```

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --clarified --rank <n> --names <ids>
```

**For a change**, `Write` the check and name files, the changed one as approved and the unchanged one
empty (both, for a new rank alone), a cleared one empty too, then run this, leaving out `--rank`
when the rank stays; `none` unranks the line. Pass `--clear` once for each part the preview showed
changed to `none`, its `<part>` being `check` or `name`, and leave it out when there is none:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n> --clear <part>
```

**For a close**, there is no file to write:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --close <S<n>>
```

Say back exactly what the script reports: a new line's `id`, which it gives only now, with its
`name`, `words`, `rank`, `names`, `check` and `clarified_from`; or what it set or closed. A refusal
is reported as printed, nothing is written to the ledger, and nothing is retried.

## Out of scope

- Holding, starting, stopping or directing a run: the ledger never acts, and nor does this.
- Proposing a rank unasked, or closing a line the person didn't say is done.
- Filing, editing or ranking a seed: `/sdlc:idea` and `/sdlc:bug`.
