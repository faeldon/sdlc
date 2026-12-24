# Build — a seed group

Read when the arguments are one or more register ids (`YYYY-MM-DD-N`) rather than a change. Its
first section takes the place of `SKILL.md`'s Steps 0 and 1; Step 2's question is `SKILL.md`'s, and
its answers for a seed are *The seed's answers*, below; its last section opens the change at the
start of Step 3.

## A seed — opened and built behind the one question

**The argument's shape picks the path.** One or more register ids (`2026-12-04-34`, as
`/sdlc:status` prints them) are a seed group, opened as one change: follow this section instead of
Steps 0 and 1, then Step 2's question, then *Step 3 — open the change*, below. Anything else is a
change, and this section doesn't apply. The first id is the group's lead: its folder,
`.sdlc/reports/seeds/<id>/`, holds the whole group's drafts, which ignores itself, and every
command after `seed` takes the lead alone (`<id>` below). The path makes no worktree, branch,
issue, commit or number before the yes: `open-seed` does all of that after it.
There is no `fresh`: the spec is drafted in the main checkout, on the base branch `new` branches
the change from.

**S1. Prepare it** (mechanical, no confirmation needed):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> [<id> …]
```

`seed` writes every entry's text, in the order given, to `<folder>/entry.md` and gives what the
intent is drafted from: `ids` (the group), `entries` (each one's `id`, `kind`, `title`, `closes`
and `origin`), the lead's `kind` and `title`, and the group's `idea` (its ideas and bugs), `fixes`
(its bugs), `nits` (its nits), `closes` (every `Issue:` number), `origin` (`host` when any entry
says `Origin: host`), with `intent_template`, `outcomes` (each open outcome's `id` and `name`, null
with no product doc), `ids_from`, `base`, `depends_on` (the numbers of the open changes that took
the group's `After:` seeds, empty when none), `notes` (`path`, `exists` and `lines` of
`<folder>/notes.md`, which it starts from the design notes kept when the seeds were filed, and
never overwrites) and `warnings` (show each). **If there are refusals,
show them and stop.** It
refuses the whole group, writing nothing, from anywhere but the main checkout on the base branch,
for an id that isn't an open seed (each refusal says why: it waits on `After:` seeds no change has
taken yet, an open change already takes it, or no entry has the id) or an open nit no change takes,
an `Issue:` line that isn't `#N`, an id another seed folder holds (or a lead's folder holding
another group: its `--discard` first), a repo whose `.sdlc/work/` is ignored, and a batch: those go
through `/sdlc:intent <id>` and its `yes, for the factory`.

**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read
`<folder>/entry.md` and the code it names, the process doc's tier table (`/sdlc:intent`'s Step 2:
propose the tier, and say why in a sentence), and, with `outcomes`, the product doc, to propose
`serves:` as its Step 1 does, `- **Moves O<n>:**` lines included. For a group, one Problem covers
every entry, as `/sdlc:intent <id> <id>` drafts one. Beyond the group's nits, take in only those
`seed`'s `offered_nits` names, the open nits on the entries' paths: for a Tier 1, those of cost
`S` or of the change's own theme whose path the change will edit, on the Approach's `Nits taken
in:` line; for a Tier 2, none, since the spec-writer is offered them from the intent. `start`
names each one taken beyond the group in its question. `Write` it to
`<folder>/intent.md`, in the intent template's shape (`intent_template`): frontmatter with
`id: NNN`, `slug:`, `tier:`, `stage: plan`, `depends_on:` (`seed`'s `depends_on`, as given,
`[<n>, <m>]`, left empty for none: never work the numbers out yourself), `serves:` (only with a
product doc), `origin:` (`seed`'s), `idea:` (`seed`'s `idea`, bare for one, `[<a>, <b>]` for
several, left empty for none), and `closes:` and `fixes:` from `seed`'s fields when they have any;
then `# NNN — <title>`, `## Problem`, `## Outcome`, `## Adds or removes` (what it adds, and
whether removing something underneath would do instead), and for a Tier 1 `## Approach`, every
section filled. With `nits`, a Tier 1's Approach holds a `Nits taken in: <id>, <id>.` line naming every
one, and a Tier 2's Problem names each nit id, so the spec-writer puts them on its Requirements'
`Nits taken in:` line: `start` refuses drafts that drop one. Keep `NNN` as it is: the number
exists only once `new` claims it.

**The design notes.** Start from the `notes.md` that `seed` wrote: with `seed`'s `notes.exists`,
`Read` `<folder>/notes.md` before drafting the intent. The line under each heading says whose word
it is, a discussion with the person or a supervisor's reading, and stays as it is. When the seed
was discussed with the person since, beyond what its entry and those notes say, add that to
`<folder>/notes.md`, before S3 and S4, in prose, under a heading and the line `> From a discussion
with the person on <today's date>.`: the decisions and why, the options turned down and why,
examples (a rendered output, a sample), and the person's words where they matter. With no notes
filed, `Write` the file the same way. The intent holds the conclusions; the notes hold the
reasoning and the examples the spec-writer would otherwise never see, and it reads them, told so by
its prompt. A seed with nothing filed and nothing discussed has none. They are never committed:
`open-seed` moves them to the change's worktree's ignored `.sdlc/reports/notes.md`, never into its
folder, where its later spec runs read them, and removes the filed ones.

**S3. For a Tier 2, draft the spec**, in the background, and end the turn
(`<id>: spec-writer started`):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <id> --task spec
```

It writes the spec template's scaffold to `<folder>/spec.md` and runs the spec-writer in the main
checkout, told the change isn't opened yet; its reply goes to `<folder>/runs/`, as Step 1 says of
a change's. When it exits, check the draft as Step 1 does, with `--recheck` once.

**A Tier 2 that waits skips S3.** When `seed`'s `depends_on` is non-empty and the group holds no
nit, go straight to S4: its question offers the hold first, which opens the change with no spec,
held at `stage: plan`, and the spec is drafted when the hold is released, on that day's base, so
it never goes stale behind the wait. A nit needs the spec's `Nits taken in:` line, so a group with
one runs S3 as usual.

**S4. Ask for the run:**

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <id> --for build
```

`start` gives what it gives for a change (the run's reviewers, rounds, light depth, `models_at` for
the draft's tier, `max_runs`, mode, `ui`, `base`), with `seed` (the lead), `ids`, `tier`, `slug`
and `spec` (true for a Tier 2), `question`, `details`, `typed` and `preview` in the seed's form (naming every id, and
the repo's setup command when it has one, which the yes then runs), `hold_only` (true for a
Tier 2 asked with no spec draft, whose question offers the hold alone), and refusals (no draft, a
Tier 2 with no spec draft and no `depends_on:` wait, or with a nit in its group, a nit of the
group missing from the drafts' `Nits taken in:` line, a `depends_on:` that leaves out a number
`seed` gave, no base): show them and stop. Its one write is `<folder>/shown`, the hashes of the
drafts it showed with the ids, the setup command and the design notes: `open-seed` refuses when any
changed after it.
Then show, naming the seeds:
the draft intent, its `serves:` and `origin:` lines each with where it came from in a comment,
as `/sdlc:intent`'s Step 3 shows them (`serves: [O3]  # proposed from <id>: O3 (Few stops)`,
`origin: self  # proposed from <id>` or `# inferred`); with `start`'s `notes.exists`, the design
notes shown whole, beside the draft intent, written by a supervisor and each part named by its own
source line, a discussion or a reading nobody discussed (the preview names them in one line,
`notes.path` and `notes.lines`); for a Tier 2 with a spec draft, the spec draft and its questions;
then the run, as Step 1 shows it for a change. Say that the only spend so
far is the spec-writer's run (with `hold_only`, there has been no spend: no spec-writer ran, and
the spec is drafted once the hold is released), and that nothing exists yet but the seed folder.
Then ask Step 2's question.

**The seed's answers.** `edit the intent`: take the person's words, rewrite `<folder>/intent.md`,
and for a Tier 2 with a spec draft also send the spec-writer the change, as a revision, with the
words `the intent was edited: <their words>` (one more run, which the question says again); then
run S4 again. `edit the intent` may correct the notes too: rewrite `<folder>/notes.md` as the
person says, and when the notes changed, the revision's words say so (`the intent was edited:
<their words>; the design notes were corrected: <what changed>`). With `hold_only` there is no spec draft to revise: rewrite the intent and run S4
again, and no spec-writer runs.
`revise a requirement`: as Step 2 says, with the line in `<folder>/decisions.md`. `change the
tier`: edit `tier:`, adding or removing the Approach; going to Tier 2 runs S3, going to Tier 1
leaves the spec draft unused; then S4 again. `draft the spec now` (offered when `hold_only`):
run S3, then S4 again, which asks the ordinary question with the spec and the hold. The draft
`intent.md`, `<folder>/notes.md` and `<folder>/decisions.md` are the only files this session writes
before the yes, all in the seed folder, each deciding nothing. **A no** (a dismissed dialog, a typed no, or `no` on a
Tier 1) removes the seed folder and nothing else; the seed stays in the register, and the notes
filed with it stay where they are:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> --discard
```

## Step 3 — open the change

**For a seed, first open the change** the yes approved:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
```

The repo's setup command it may run can take minutes, so run it with `run_in_background` and read
its JSON when it exits, before carrying on.

It refuses, running nothing, when a draft, the group or the setup command changed after `start`
showed it, or one of the group is no longer open: show the refusal and stop. Otherwise it runs
`sdlc.py new` (the worktree, the branch and, with GitHub numbering, the issue), then the repo's
`commands.worktree_setup` when the question named it, once, from the main checkout, as
`/sdlc:intent`'s Step 5 does; writes the approved intent as the change's `intent.md` with its number
and the group on its `idea:`, `fixes:` and `closes:` lines, moves a Tier 2's spec draft into the
change's `runs/` with the scaffold's frontmatter, and the spec-writer's run records and
`decisions.md` with it, records its `closes:`, syncs the issue, removes the design notes filed with
the group once the change has them (`notes_failed` names any it couldn't) and removes the seed
folder. It gives
`change`, its `worktree`, `head`, the `issue` it opened and `setup` (its `command`, `exit` and
`output`'s tail, or `skipped` on a rerun after it ran) with `setup_ok`: show the setup's result, and
a failed one with its exit and output, then carry on, as intent does; a failed `sync` is reported,
not a stop either. A stop part way is finished by running it again, which never runs `new` twice.
From here the change is `<NNN>`, `change`'s number: carry on with `SKILL.md`'s Step 3, from its spec
draft's `write-spec`, as for a change with a spec draft (Tier 2) or without one (Tier 1), with
`open-seed`'s `head` as every `verdicts`'s `--head`, and with the yes's words, if any, written into
the change's `decisions.md` now.
