---
name: idea
description: File an idea in .sdlc/work/inbox.md, or edit or retire one, or retire a nit — takes the idea in the person's own words, offers to grill an unclear one nobody discussed (plain-text rounds of decisions, each with a recommended answer, facts looked up by Explore agents rather than asked), checks the register for one that already covers it, drafts the entry with an id from next-entry (and an After line when it follows another seed), or several entries when the idea is better split, and after one approval commits the inbox alone on the base branch as "File <id>" ("File <id>, <id>" for several), "Update <id>" or "Retire <id>". Use from any checkout, a change's worktree included, when someone has an idea for later; `--themes` proposes a Theme line for every idea and bug lacking one, when status says many do; `--groom` reads every open seed whose code moved against the code as it is now and proposes keeping, rewording, retiring or retagging each, and which to build together, when status says Groom due; `--retire <id> <reason> [why]` retires that entry straight away, with no edit-or-retire question. Not for something already broken (/sdlc:bug files it), not for building the idea (the command status names opens the change that builds it), and never for editing code.
argument-hint: "[the idea, an entry's id to edit or retire, --retire <id> <reason> [why], --themes, or --groom]"
allowed-tools:
  - AskUserQuestion
  - Read
  - Write
  - Agent(Explore)
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groom *)'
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
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries
```

Run it from any checkout: ideas come up in the middle of other work. The commit in Step 5 always
lands on `git.base` from `config`, in the main checkout.

**What the argument is**, read in this order: `--retire <id> <reason> [why]` is that entry to
retire (Step 2); `--themes`, alone, is the themes pass (Step 2); `--groom`, alone, is the groom
pass (Step 2); an entry's id alone
(`2026-10-01-2`) is that entry to edit or retire; anything else, a word like `themes` or
`retire` included, is a new idea in the person's words. No idea starts with `--`.

`entries` prints every open entry as the main checkout holds it. If one already covers the idea, say
which and ask whether to sharpen that one instead: one idea, one entry.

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

**An unclear idea: offer to grill it.** For a new idea, once its words are taken, offer the
grilling when two things hold: nothing earlier in this session discussed the idea, and it shows at
least one of these signs:

- no outcome a person could check;
- several things that could each be built alone;
- a decision the entry would leave open, which whoever builds it would have to guess.

Offer it once, in plain text, and end the turn: `Grill it before filing? (yes / file it as told)`.
Only after a yes, read `grill.md`, beside this file
(`${CLAUDE_PLUGIN_ROOT}/skills/idea/grill.md`), and follow it until it stops. Any other answer goes
on to Step 3 exactly as it would have. Never offer it for an edit, a retirement, `--retire`,
`--themes`, `--groom`, an idea already discussed, or one that turns out to be a bug.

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
  or, in an older register, the `[building]` tag) is never retired here: its change's close removes
  it, or `/sdlc:drop` says why not. A `[bug]` is `/sdlc:bug`'s to retire.
- **Retire** a `[nit]` no change will take in: the reason is one of `duplicate` (another entry
  says it), `stale` (the code it names has moved on) or `wontfix` (true, but not worth doing),
  said with a line on why. A nit an open change takes in (by id on its `Nits taken in:` line, or
  on a `Retire` line of its `entries.md`) is retired by that change's close: the script
  refuses it, naming the change.

**Themes for what has none**, when the argument is `--themes` (status says `N ideas and bugs have
no theme`). See what is being built:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status --all
```

Under *Next up*, its `N being built` line lists each entry an open change's `idea:` or `fixes:` line
names (or, in an older register, the `[building]` tag), one `<id> <title> — <change>` line each.
From Step 0's `entries`, take every `[idea]` and `[bug]` with no `Theme:` line, leaving out each
entry that list names: status counts no theme for a seed being built, and its change's close
takes it out of the register. With no *Next up* section, no idea or bug is open but those being
built, and there is nothing to propose: say so and stop. Propose a theme for each: a word the
register's `Theme:` lines already hold, nits' included, the one closest to the entry; a new one
only where none fits, one word or a short kebab-case phrase, and the same new word for the
entries that share it. This touches a `[bug]` only to add its `Theme:`, the one edit of a bug
that isn't `/sdlc:bug`'s. Skip Step 1.

**The seeds against the code**, when status says `■ Groom due`:

- **`--groom`**, alone, is the groom pass: follow `groom.md`, beside this file
  (`${CLAUDE_PLUGIN_ROOT}/skills/idea/groom.md`), read only when the argument is `--groom`, up to
  its table, which Step 3 shows. Skip Step 1.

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
| A grilling | Its three kinds of line, kept apart: each decision the person settled, as theirs, a bare yes to a recommendation included; each fact an Explore agent found, as looked up, with its path; each decision still open when the person said to file now, its recommendation written as a recommendation, never as the person's |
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

A grilling's notes go under the discussion's line, each kind of line under its own heading:

```
## Decided by the person
- <decision>: <answer>. <why, in a line; "the recommendation, taken with a yes" where it was>

## Looked up
- <fact> (<path>)

## Still open
- <decision>? Recommended, not decided: <answer>. <why>
- (needs a spike: <what would settle it>) <decision>? Recommended, not decided: <answer>. <why>
```

A still-open decision only trying it could settle opens its bullet with the tag, as `grill.md`
says.

Show them whole, beside the entry. They are never committed, so they may hold what the public entry
can't, but never a password, token or key: they are plain text, and a later session reads them.
Several ideas from one discussion each get notes that stand alone, with what they share repeated.
Only a new entry gets notes: an edit, a retirement and `--themes` write none.

**An idea better as several seeds.** After a grilling or a discussion, never for an idea filed as
told, an idea that holds several things, each of which could be built and landed on its own, is
drafted split. Say why in one line before the drafts. Take every id in one call,
`next-entry --count <n>` with `<n>` the seeds, and show each entry as above with its own id and
its own notes, which stand alone. An `After:` line names a sibling's id only where that seed has
to wait for it, never as a chain for order's sake: status holds back every seed whose `After:`
seed is still open. A seed an open entry already covers is left out and named: one idea, one
entry. At `edit them` the person may drop a seed, or have it filed as one: take the ids again for
the new count, which spends none, show it, and ask again.

For an edit, the entry as it becomes; for a retirement, the entry and its reason, and that its
design notes, if it has any, are removed with it. For `--groom`, the groom's table, as `groom.md`
lays it out, which the person may change or drop any row of. For `--themes`, one table, a row per
entry, which the person may change, drop or merge any row of:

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

For several ideas: `Append these <n> ideas to .sdlc/work/inbox.md as <ids> and commit them as "File <ids>"? (yes / edit them / no)`,
or, when any has design notes, `Append these <n> ideas to .sdlc/work/inbox.md as <ids>, commit them as "File <ids>" and keep the notes of <ids with notes>, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit them / no)`.

For an edit: `Change <id> in .sdlc/work/inbox.md as shown and commit it as "Update <id>"? (yes / no)`; for a
retirement: `Remove <id> from .sdlc/work/inbox.md as <reason> and commit it as "Retire <id>"? (yes / no)`;
for `--themes`: `Add these <n> Theme: lines to .sdlc/work/inbox.md and commit them as "Update
<ids>"? (yes / edit a row / no)`.

For `--groom`, with `<subject>` the commit's subject (`Retire <ids>; Update <ids>; Groom register`):
`Make these <n> edits to .sdlc/work/inbox.md and commit them as "<subject>" with an Sdlc-Groomed: trailer? (yes / edit a row / no)`,
or, with every row `keep`: `Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? (yes / no)`.
A retag and a build group are shown, never written.

When `config`'s `register.backend` is `issues`, the register is on GitHub issues and nothing is
committed, so ask in its words instead, naming the issue or comment the yes writes:

> `Open an issue labelled sdlc:idea for <id>, holding the entry as its first comment? (yes / edit it / no)`

With design notes:

> `Open an issue labelled sdlc:idea for <id>, holding the entry as its first comment and its notes as a second, which everyone who can read the repo can see? (yes / edit it / no)`

For an edit: `Edit <id>'s comment on its issue as shown? (yes / no)`; for a retirement:
`Mark <id>'s comment retired as <reason> and close its issue? (yes / no)`; for `--themes`:
`Set these <n> Theme: lines on their entries' comments and issues? (yes / edit a row / no)`; for
`--groom`: `Make these <n> edits on the register's issues and record the groom? (yes / edit a row / no)`,
or, with every row `keep`: `Record a groom of the register's issues that changes nothing? (yes / no)`.
A retired nit's issue is its theme's, `Nits: <theme>`, which stays open while it holds another.

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and the entry exactly as it
will be appended, then its design notes when it has any (for several, every entry, each followed by
its notes; for an edit, the entry as it becomes; for a retirement, the entry and its reason; for
`--themes`, the table; for `--groom`, the groom's table, then each entry as it becomes and each
retirement with its reason, and that a retired seed's design notes go with it) as the `preview` of
each yes option. A preview past 40 lines keeps its
approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no
file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask the same
text, answers in parentheses, right after what the preview holds, and stop.

**Write nothing until the human says yes,** the notes included. Approval is for this entry and the
notes shown with it only, for several, those entries and their notes, or for `--themes` and
`--groom`, the rows shown.

## Step 5 — Write and record it

`Write` what was approved to `<id>.md` in the folder `config`'s `work.edits` names (several ideas
and `--themes`: the first id's):

- **a new idea:** the entry, as shown; for several, every one, a blank line between;
- **an edit:** an `Update <id>` line, a blank line, then the entry as it becomes;
- **a retirement:** a `Retire <id>: <reason>` line;
- **`--themes`:** a `Set <id> Theme: <theme>` line for each approved row.
- **`--groom`:** a `Retire <id>: <reason>` line for each retirement, first, then, for each
  reworded seed and each added `After:` line, an `Update <id>` line, a blank line and the entry
  as it becomes.

With design notes approved, `Write` them too, as approved, to `<id>.notes.md` beside it, before
the command: the script moves them where they are kept, or, on GitHub issues, posts them on the
entry's issue.

Then:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --from <file> --notes <id>
```

`--notes` only for a new entry whose design notes were approved, once for each, so several ideas
are one `File <id>, <id>` commit. For `--groom`, the groom is recorded with its edits:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --from <file> --groomed
```

or, with every row `keep`, by `inbox-commit --groomed` alone, writing no file. It refuses an edit a
groom may not make: an entry an open change takes, a bug's or a nit's words, and a changed tag. From any checkout, the script makes the edit in the main
checkout, commits the inbox alone and removes the file. It refuses, writing
nothing, an edit that doesn't fit what is there, and a main checkout with anything uncommitted or
not on `git.base`. On a refusal, say what it printed and stop. It never pushes. On GitHub issues it
commits nothing: its report's `issues` names each issue written, and a refusal it ends with is
safe to run again, since what was written is skipped.

Its report's `notes` says where each id's notes went: a `path` in the main checkout, or, on GitHub
issues, the comment's `url`. A null one comes with a `why` (git wouldn't ignore them there, or
GitHub refused them): give it, and the notes stay where they were written. For a retirement,
`notes_removed` names the entry whose notes went with it, and `notes_failed` any the script
couldn't remove.

## Step 6 — Report and stop

Give the commit, each entry's id, where its notes are when it has any, and the next action: the
command `status` names for it when the human wants it built now, which starts the change that builds
it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or nothing, and
`/sdlc:status` puts it forward. After `--groom`, also each retag as the `/sdlc:bug` command
`groom.md` names for it, each seed an open change takes and was left, and each build group's
command.

## Out of scope

- Building the idea, or opening the change that builds it: that's the command `status` names.
- Bugs: `/sdlc:bug` files them. Nits: ship and the factory's landing file those; this skill
  only retires one.
- Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.
