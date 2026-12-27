---
name: bug
description: File a bug in .sdlc/work/inbox.md, or retire or retag one — interviews for what broke and how to reproduce it, takes an id and a severity from the process doc's words, offers the change that last touched the code as its `Introduced by:`, and after one approval commits the inbox alone on the base branch as "File <id>", "Retire <id>" or "Update <id>". Use from any checkout, a change's worktree included, when something already shipped is broken, when a /sdlc-factory:review report proposes bugs to file (given its path), or a bug turns out to be a feature request or a duplicate; `--retire <id> <reason> [why]` retires that entry straight away, with no retire-or-retag question, and `--retag <id> <tag>` retags it straight away, the same way; in a host, a bug in the plugin itself is filed instead as a public issue on the plugin's repo, after the same one approval. Not for something nobody has built yet (an idea, which /sdlc:idea files), not for fixing the bug (the command status names opens the change that builds it), and never for editing code.
argument-hint: "[what broke, an entry's id to retire or retag, --retire <id> <reason> [why], --retag <id> <tag>, or a review report's path]"
allowed-tools:
  - AskUserQuestion
  - Read
  - Write
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py bugs *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py upstream *)'
disable-model-invocation: true
---

# Bug — file what's already broken

A bug is something that shipped and is broken, with a way to see it. It goes in `.sdlc/work/inbox.md`
beside the seeds, tagged `[bug]` and given a severity, so `/sdlc:status` puts it first and
`/sdlc:retro` can count it. This skill files one, retires one that turned out not to need a fix,
or retags an entry that was filed as the wrong kind. It never fixes anything: the fix is a change,
opened with the command `status` names, which links it with `fixes:`.

**It commits one file, the inbox, alone.** When there is more to a bug than its entry says, it also
writes the design notes, one file git ignores, for the change that fixes it. Everything else is the
script's. A bug in the plugin, met in a host, is the one exception: it goes to the plugin's own
repo as a public issue, from an input file in the git common dir, and nothing in the host is
committed.

## Step 0 — See what's there (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py bugs && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py upstream
```

Run it from any checkout: a bug turns up at any stage of a change. The commit in Step 5 always lands
on `git.base` from `config`, in the main checkout.

**What the argument is**, read in this order: `--retire <id> <reason> [why]` is that entry to
retire, and `--retag <id> <tag>` that entry to retag (Step 2); an entry's id alone (`2026-10-01-2`) is that entry to retire or retag; a path to
a report under `.sdlc/reports/` is that report (Step 1); anything else, a word like `retire`
included, is a new bug in the person's words. No bug starts with `--`.

`bugs` lists the open bugs and `severities`, the process doc's words for how bad one is (`docs.process`,
its section on bugs, else the plugin's guide, `docs.process.guide`), most severe first. If the bug is already listed, say which and stop: one bug,
one entry. `entries` prints every open entry as the main checkout holds it. `upstream` says whether
a bug in the plugin can be filed on the plugin's repo from here: `own_repo`, `available` and `why`,
the `repo` (from the plugin's manifest, never typed), the `gh` `login`, the `input` file, and
`new_issue_url`.

## Step 1 — Ask what broke

**Whose bug it is.** When `upstream`'s `own_repo` is true, never ask: this is the plugin's own
repo, and every bug is filed here. In a host, ask first whether the bug is in the host's own work,
or in the plugin (an `/sdlc:` or `/sdlc-factory:` skill, `sdlc.py` or `factory.py`, the plugin's
docs). You may propose the plugin when the bug as told is a failing `sdlc.py` or `factory.py`
call, one of those skills, or the plugin's docs, but never decide alone: the person says which.
A bug in the host's own work goes on as below, unchanged.

**A bug in the plugin** is told in its own fields, and only these leave the host: a title; what
happens, and what should happen instead; how to see it; and, from the session, the failing
plugin command, its exit, and what it printed. Ask for the first three; take the last three from
the session as they were, and ask only when the session doesn't hold them. No severity, paths,
theme or `Introduced by:`: the plugin's repo triages it. Then go to Step 3.

Ask only about what the human hasn't said:

- **What happens**, and what should happen instead.
- **How to see it**: the command, the input, the steps. A bug nobody can reproduce yet is still
  filed, saying so.
- **Where**: the paths it lives in, as far as anyone knows.
- **How bad**: one of `severities`, with the process doc's meaning for each beside it. Never pick
  for the human.

Don't ask for these two; propose the first and take the second only when it's said:

- **Its theme**: a word the open entries already use in their `Theme:` lines, the one closest to the
  bug, or a new one when none fits. Status groups entries by it. The person may change it or drop
  it. A bug filed without one gets it later from `/sdlc:idea --groom`, which proposes a theme for
  every idea and bug with none: its `Theme:`, and a `Priority:` the person gives, are the only
  lines of a bug the groom changes.
- **Its priority**, only when the person says it's more urgent than its severity
  (`Priority: high`) or can wait (`Priority: low`). Status puts high before everything else, low
  after it; with no line, a bug ranks by its severity.

Write it so it names no host. A report from another repo says what the plugin did, never which
repo it was in, or what that repo builds.

**Where it came in.** With the paths known, ask the script which change last touched them:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py bugs --introduced <path> <path>
```

Offer what it names as the bug's `Introduced by:`, and write the line only when the human
confirms one. `/sdlc:retro` counts escapes per introducing change against its tier, so a guess
written down would count as a finding. A path it names no change for was last touched outside a
change, and gets no line.

**From a report.** When the argument is a path to a report `/sdlc-factory:review` wrote (under
`.sdlc/reports/`), `Read` it instead of interviewing: each `## [?] [bug] <title>` block is a
proposed bug, with what's wrong, a proposed `Severity:` and its `Paths:`. List them, and ask which
to file: the person picks, and may change a title, a severity or the text, and gives one to a
block that has no `Severity:` line, from `severities` like any bug's; one already listed by
`bugs` is a duplicate, said and left out. Then, for each picked bug, ask `bugs --introduced` about
its paths and offer its `Introduced by:` as above. Everything from here on covers all of the
picked bugs at once: one draft, one WAIT, one commit.

## Step 2 — Retiring or retagging instead

When the argument is an entry's id, or the human wants one gone or moved:

- **`--retire <id> <reason> [why]`** goes straight to the retirement below and asks no other
  question: no retire-or-retag, and no reason when one is given. The reason must be one of a
  bug's: `duplicate`, `not-a-bug`, `wontfix` or `cant-reproduce`. A missing or wrong one is asked
  for, from that list. `why` is the line on why; ask for it when it's missing. An `[idea]` or a
  `[nit]` is `/sdlc:idea --retire`'s: say so and stop.
- **`--retag <id> <tag>`** goes straight to the retag below and asks no other question: no
  retire-or-retag. The tag is `idea` or `bug`, the kind the entry isn't; a missing or wrong one is
  asked for. A `[bug]` that becomes an `[idea]` loses its `Severity:` and `Introduced by:` lines.
  An `[idea]` (or an older `[seed]`) that becomes a `[bug]` needs a `Severity:` line: ask for one
  of `severities`, never pick it. A `[nit]` is never retagged: say so and stop.
- **Retire** a bug that needs no fix: the reason is one of `duplicate`, `not-a-bug`, `wontfix` or
  `cant-reproduce`, said with a line on why. A bug fixed by a change is never retired here:
  `/sdlc:close` removes it in the change's `Close` commit. An entry with an `Issue:` line was filed
  from those issues, which stay open and labelled: say so in Step 6, and that each is closed by hand
  on the tracker, with the same reason.
- **Retag** an entry filed as the wrong kind: a `[bug]` that is really a request becomes a
  `[idea]`, and an `[idea]` (or an older `[seed]`) that describes something broken becomes a
  `[bug]` with its `Severity:` line, its lines changing as `--retag` above says. Its id stays the
  same, so whatever names it still does.

## Step 3 — Draft and show it

For a new bug in the host's own work (or any bug, in the plugin's own repo), take its id:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry
```

Show the entry exactly as it will be appended. Keep it short: a title, two to four lines of what
and why, how to see it, and its key lines. The reasoning goes in the design notes, below:

```
## [<id>] [bug] <title: what's broken, in a few words>

<What happens, and what should happen instead, two to four lines. How to see it.>

Severity: <one of severities>
Paths: <path>, <path>
Introduced by: <NNN-slug, only as confirmed>
Theme: <theme, unless the person dropped it>
Priority: <high or low, only when the person said so>
Origin: <host, only when the person's account says it was found in another repo>
```

The `Origin: host` line says the bug was found using the plugin in another repo, never which
one; an intent fixing it proposes it as its `origin:`. A bug found here gets no line.

**The design notes.** Ask yourself, for each new entry, whether there is more than the entry says.
The session that held the discussion may be gone by the time the bug is fixed, so this is when it
is kept:

| What came before filing | Notes |
|---|---|
| A discussion | What was decided and why, what was turned down and why, examples, and the person's words where they matter |
| Nothing, and the fix is obvious | None |
| Nothing, and the bug is clear but its fix not trivial | Your own reading of it |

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
Several bugs from one discussion each get notes that stand alone, with what they share repeated.
Only a new entry gets notes: a retirement and a retag write none. A bug from a review
report gets them only when the person discussed it, and a bug in the plugin, met in a host, never.

**A bug in the plugin.** `Write` the file `upstream`'s `input` names, these headings and nothing
else, each followed by its text as told:

```
## Title
## What happens
## What should happen
## How to see it
## Command
## Exit
## Output
```

Then render the issue from it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py upstream --render
```

It prints `title`, `body`, `key`, `left_out` and `already`. The script, not you, decides what the
body holds: every path, name and value that would identify the host is cut, and a field that
still would is left out, saying so. Show the title and the body exactly as printed, in the message
and in the dialog's `preview`, and say what `left_out` names. When `already` names an issue, it was
filed before: give its URL and stop. When `upstream`'s `available` is false, say its `why`, show
the body and `new_issue_url` to paste it there by hand, and stop: nothing is filed, and the bug is
done.

For a retirement, the entry and its reason, and that its design notes, if it has any, are removed
with it; for a retag, the whole entry as it becomes. From a report, take every id in one
call, `next-entry --count <n>` with `<n>` the bugs picked, and show each entry as above with its own
id, `[?]` replaced.

## Step 4 — WAIT for explicit approval

Ask literally, with the entry's id and what happens to it:

> `Append this bug to .sdlc/work/inbox.md as <id> and commit it as "File <id>"? (yes / edit it / no)`

With design notes, ask instead:

> `Append this bug to .sdlc/work/inbox.md as <id>, commit it as "File <id>" and keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit it / no)`

For a retirement: `Remove <id> from .sdlc/work/inbox.md as <reason> and commit it as "Retire <id>"? (yes / no)`;
for a retag: `Retag <id> as [<tag>] and commit it as "Update <id>"? (yes / no)`; from a report:
`Append these <n> bugs to .sdlc/work/inbox.md as <ids> and commit them as "File <ids>"? (yes / edit them / no)`,
or, when any has design notes, `Append these <n> bugs to .sdlc/work/inbox.md as <ids>, commit them as "File <ids>" and keep the notes of <ids with notes>, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit them / no)`;
for a bug in the plugin, with `upstream`'s `repo` and `login`:
`File this bug publicly on <owner/name> as <login>? Anyone can read it. (yes / edit it / no)`,
its dialog's `preview` the body as rendered. On `edit it`, rewrite the input file, render it again,
show it, and ask again.

When `config`'s `register.backend` is `issues`, the register is on GitHub issues and nothing is
committed, so a bug for the register asks in its words instead, naming the issue the yes writes:

> `Open an issue labelled sdlc:bug for <id>, holding the entry as its first comment? (yes / edit it / no)`

With design notes:

> `Open an issue labelled sdlc:bug for <id>, holding the entry as its first comment and its notes as a second, which everyone who can read the repo can see? (yes / edit it / no)`

For a retirement: `Mark <id>'s comment retired as <reason> and close its issue? (yes / no)`;
for a retag: `Retag <id>'s comment and its issue as [<tag>]? (yes / no)`; from a report:
`Open an issue labelled sdlc:bug for each of <ids>, each holding its entry as its first comment? (yes / edit them / no)`.

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and the entry exactly as it
will be appended, then its design notes when it has any (for a retirement, the entry and its
reason; for a retag, the whole entry as it becomes; from a report, every entry; for a bug in
the plugin, the body as rendered) as the `preview` of each yes option. A preview past 40 lines keeps
its approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no
file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask the same
text, answers in parentheses, right after what the preview holds, and stop.

**Write nothing until the human says yes,** the notes included. Approval is for this entry and the
notes shown with it only.

## Step 5 — Write and record it

**A bug in the plugin** is filed, only after a chosen yes, under the key the body was shown with:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py upstream --send --key <key>
```

It files under the person's own `gh` login, and records the key before and after, so a rerun never
files twice. It refuses a key the input no longer renders to: render it again, show it, and ask
again. With `filed` null, it filed nothing: say its `why`, and show the body and `new_issue_url` to
paste it there by hand. Nothing in the host is written or committed; skip to Step 6.

`Write` what was approved to `<id>.md` in the folder `config`'s `work.edits` names (several bugs: the
first id's):

- **a new bug:** the entry, as shown; from a report, every one, a blank line between;
- **a retirement:** a `Retire <id>: <reason>` line;
- **a retag:** an `Update <id>` line, a blank line, then the whole entry as it becomes.

With design notes approved, `Write` each too, as approved, to `<id>.notes.md` beside it, before
the command: the script moves them where they are kept, or, on GitHub issues, posts them on the
entry's issue.

Then:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --from <file> --notes <id>
```

`--notes` only for a new entry whose design notes were approved, once for each. The report stays
where it was: it is ignored, and the person may delete it. From any checkout, the script makes the
edit in the main checkout, commits the inbox alone and removes the file. It refuses, writing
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

For a bug in the plugin: the issue's URL, and that it is followed there; nothing is filed in the
register.

Give the commit, the entry's id and severity, where its notes are when it has any, and the next
action: the command `status` names for it when the human wants it fixed now, which starts the change
that builds it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or
nothing, and `/sdlc:status` puts it forward by severity.

## Out of scope

- Fixing the bug, or opening the change that builds it: that's the command `status` names.
- Ideas: `/sdlc:idea` files them. Nits: ship writes those.
- Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.
