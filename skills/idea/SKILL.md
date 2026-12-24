---
name: idea
description: File an idea in .sdlc/work/inbox.md, or edit or retire one, or retire a nit — takes the idea in the person's own words, checks the register for one that already covers it, drafts the entry with an id from next-entry (and an After line when it follows another seed), and after one approval commits the inbox alone on the base branch as "File <id>", "Update <id>" or "Retire <id>". Use from any checkout, a change's worktree included, when someone has an idea for later; `--themes`, from the main checkout, proposes a Theme line for every idea and bug lacking one, when status says many do; `--retire <id> <reason> [why]` retires that entry straight away, with no edit-or-retire question. Not for something already broken (/sdlc:bug files it), not for building the idea (the command status names opens the change that builds it), and never for editing code.
argument-hint: "[the idea, an entry's id to edit or retire, --retire <id> <reason> [why], or --themes]"
allowed-tools:
  - AskUserQuestion
  - Read
  - Write
  - Edit
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
disable-model-invocation: true
---

# Idea — file what's worth doing later

An idea is something nobody has built yet: a change worth making, said before anyone opens it. It
goes in `.sdlc/work/inbox.md` as a seed, tagged `[idea]`, so `/sdlc:status` can put it forward with
the command `status` names, which opens the change that builds it. This skill files one, edits one, or retires
one nobody will build. It never builds anything.

**It commits one file, the inbox, alone.** When there is more to an idea than its entry says, it
also writes the design notes, one file git ignores, for the spec that is written later. Everything
else is the script's.

## Step 0 — See what's there (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config
```

Run it from any checkout: ideas come up in the middle of other work. The commit in Step 5 always
lands on `git.base` from `config`, in the main checkout. When `config`'s `work.dir` is inside
`.claude/worktrees/`, the session is in a change's worktree: note it, since Step 5 then names the
entry it files.

**What the argument is**, read in this order: `--retire <id> <reason> [why]` is that entry to
retire (Step 2); `--themes`, alone, is the themes pass (Step 2); an entry's id alone
(`2026-10-01-2`) is that entry to edit or retire; anything else, a word like `themes` or
`retire` included, is a new idea in the person's words. No idea starts with `--`.

Read the register, the file `config`'s `work.register` names. If an entry already covers the idea,
say which and ask whether to sharpen that one instead: one idea, one entry.

## Step 1 — Take the idea in the person's words

Ask only about what the human hasn't said:

- **What it is**, and **why it's worth doing**: the problem it answers, or what it would let
  someone do.
- **What it waits on**: another seed it follows, by id. That becomes an `After: <id>` line.

Don't ask for these two; propose the first and take the second only when it's said:

- **Its theme**: a word the register's other entries already use in their `Theme:` lines
  (`tests`, `docs`…), the one closest to the idea, or a new one when none fits. Status groups
  entries by it, so a theme is work that can be taken on together. The person may change it or
  drop it.
- **Its priority**, only when the person says it's urgent (`Priority: high`) or can wait
  (`Priority: low`). Status puts high before everything else and low after it; with no line it
  ranks where its kind does.

Keep their words. Draft it in neutral terms, so it names no host: an idea from another repo says
what the plugin should do, never which repo it came from, or what that repo builds. An idea that
describes something already broken is a bug: say so and stop, `/sdlc:bug` files it.

## Step 2 — Editing or retiring instead

When the argument is an entry's id, or the human wants one changed or gone:

- **`--retire <id> <reason> [why]`** goes straight to the retirement below and asks no other
  question: no edit-or-retire, and no reason when one is given. The reason must be one of the
  entry's kind's: an idea's `duplicate`, `superseded` or `declined`; a nit's `duplicate`, `stale`
  or `wontfix`. A missing or wrong one is asked for, from that kind's list. `why` is the line on
  why; ask for it when it's missing. A `[bug]` is `/sdlc:bug --retire`'s: say so and stop.
- **Edit** an idea's title or prose in place. Its id stays the same, so whatever names it still
  does.
- **Retire** an idea nobody will build: the reason is one of `duplicate`, `superseded` or
  `declined`, said with a line on why. An idea an open change builds (its `idea:` line names it,
  or, in an older register, the `[building]` tag) is never retired here: its change removes it at
  ship, or `/sdlc:drop` says why not. A `[bug]` is `/sdlc:bug`'s to retire.
- **Retire** a `[nit]` no change will take in: the reason is one of `duplicate` (another entry
  says it), `stale` (the code it names has moved on) or `wontfix` (true, but not worth doing),
  said with a line on why. A nit an open change takes in (by id on its `Nits taken in:` line, or
  on a `Retire` line of its `entries.md`) is that change's to retire at ship: the script refuses
  it, naming the change.

**Themes for what has none**, when the argument is `--themes` (status says `N ideas and bugs have
no theme`). Only from the main checkout: when `work.dir` is inside `.claude/worktrees/`, say that
a worktree's copy of each entry may be older than the main checkout's, which filing from here
would put back, and stop. Otherwise, see what is being built:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status --all
```

Under *Next up*, its `N being built` line lists each entry an open change's `idea:` or `fixes:`
line names (or, in an older register, the `[building]` tag), one `<id> <title> — <change>` line
each. From the register you read in Step 0, take every `[idea]` and `[bug]` with no `Theme:` line,
leaving out each entry that list names: status counts no theme for a seed being built, and its
change takes it out of the register at ship. With no *Next up* section, no idea or bug is open but those being built, and there is nothing
to propose: say so and stop. Propose a theme for each:
a word the register's `Theme:` lines already hold, nits' included, the one closest to the entry;
a new one only where none fits, one word or a short kebab-case phrase, and the same new word for
the entries that share it. This touches a `[bug]` only to add its `Theme:`, the one edit of a bug
that isn't `/sdlc:bug`'s. Skip Step 1.

## Step 3 — Draft and show it

For a new idea, take its id:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry
```

Show the entry exactly as it will be appended. Keep it short: a title, two to four lines of what
and why, and its key lines. The reasoning goes in the design notes, below:

```
## [<id>] [idea] <title: what it would do, in a few words>

<What it is and why it's worth doing, in the person's words, two to four lines.>
After: <id, only when it follows another seed>
Theme: <theme, unless the person dropped it>
Priority: <high or low, only when the person said so>
Origin: <host, only when the person's account says it was found in another repo>
Raised <today's date>.
```

The `Origin: host` line says the idea was found using the plugin in another repo, never which
one; an intent taking the seed proposes it as its `origin:`. An idea found here gets no line.

**The design notes.** Ask yourself, for each new entry, whether there is more than the entry says.
The session that held the discussion may be gone by the time the idea is built, so this is when it
is kept:

| What came before filing | Notes |
|---|---|
| A discussion | What was decided and why, what was turned down and why, examples, and the person's words where they matter |
| Nothing, and the idea is obvious | None |
| Nothing, and the idea is clear but not trivial | Your own reading of it |

Draft them in prose, under a heading and one line saying where they come from, which tells the
spec's writer whose word they are. Never give your own reading as the person's words:

```
# <id> — <title>

> From a discussion with the person on <today's date>.
```

or, for your own reading:

```
> The supervisor's reading, not discussed; shown in the filing question on <today's date>.
```

Show them whole, beside the entry. They are never committed, so they may hold what the public entry
can't, but never a password, token or key: they are plain text, and a later session reads them.
Several ideas from one discussion each get notes that stand alone, with what they share repeated.
Only a new entry gets notes: an edit, a retirement and `--themes` write none.

For an edit, the entry as it becomes; for a retirement, the entry and its reason, and that its
design notes, if it has any, are removed with it. For `--themes`, one table, a row per entry, which
the person may change, drop or merge any row of:

```
id             kind  title                                          theme
2026-10-24-1   idea  UX and UI reviewers for the factory, and how…  factory
2026-10-25-4   idea  A changelog that keeps its own layout          release
```

## Step 4 — WAIT for explicit approval

Ask literally, with the entry's id and what happens to it:

> `Append this idea to .sdlc/work/inbox.md as <id> and commit it as "File <id>"? (yes / edit it / no)`

With design notes, ask instead:

> `Append this idea to .sdlc/work/inbox.md as <id>, commit it as "File <id>" and keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit it / no)`

For an edit: `Change <id> in .sdlc/work/inbox.md as shown and commit it as "Update <id>"? (yes / no)`; for a
retirement: `Remove <id> from .sdlc/work/inbox.md as <reason> and commit it as "Retire <id>"? (yes / no)`;
for `--themes`: `Add these <n> Theme: lines to .sdlc/work/inbox.md and commit them as "Update
<ids>"? (yes / edit a row / no)`.

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and the entry exactly as it
will be appended, then its design notes when it has any (for an edit, the entry as it becomes; for
a retirement, the entry and its reason; for a retag, the heading and lines as they become; for
`--themes`, the table) as the `preview` of each yes option. A preview past 40 lines keeps its
approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no
file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask the same
text, answers in parentheses, right after what the preview holds, and stop.

**Write nothing until the human says yes,** the notes included. Approval is for this entry and the
notes shown with it only, or for `--themes`, the rows shown.

## Step 5 — Write and record it

**The register is the file `config`'s `work.register` names:** `.sdlc/work/inbox.md` in this
checkout. Write entries there, never into a second file beside it, which would hide every entry the
first one holds.

`Edit` the register as approved: append a new entry after the last one, change an edited one in
place, or delete a retired one from its heading to the line before the next `## `. If it doesn't
exist, `Write` it at that path first from `templates["inbox.md"]` in `config`, as it is, then
append. For `--themes`, add `Theme: <theme>` to each approved entry after its last `Key: value`
line, or after its prose when it has none, and change nothing else. Then:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit <id> --reason <id>=<reason> --notes <id>
```

The `<id>` only from a change's worktree, `--reason` only for a retirement, and `--notes` only for
a new entry whose design notes were approved. From the main checkout the script commits the inbox
alone, and refuses before writing anything if anything else there is uncommitted, or an entry is
gone without a reason. From a worktree it files the entry it names into the main checkout's
register and commits it there, refusing if the main checkout has anything uncommitted or isn't on
`git.base`, then puts the entry back as it was in the worktree, which gets it from `git.base` when
it next comes up to date. On a refusal, say what it printed and stop. It never pushes.

**Then the notes, once it is committed.** `Write` them as approved to the `path` that `notes` in
its report gives for the id, in the main checkout from anywhere. A null `path` means git wouldn't
ignore them there: write none, and give its `why`. For a retirement, `notes_removed` names the entry
whose notes went with it, and `notes_failed` any the script couldn't remove.

## Step 6 — Report and stop

Give the commit, the entry's id, where its notes are when it has any, and the next action: the
command `status` names for it when the human wants it built now, which starts the change that builds
it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or nothing, and
`/sdlc:status` puts it forward.

## Out of scope

- Building the idea, or opening the change that builds it: that's the command `status` names.
- Bugs: `/sdlc:bug` files them. Nits: ship and the factory's landing file those; this skill
  only retires one.
- Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.
