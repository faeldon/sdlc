# Idea — the groom

> What `/sdlc:idea --groom` follows once `SKILL.md`'s Step 2 sends it here: the pass that checks
> every open seed against the code as it is now, themes what has no theme, and lists what nobody
> ranked. `SKILL.md` names this file in its Step 2, and
> holds the WAIT that approves what the pass proposes, and the commit that records it.

## What it is for

A seed is written against the code as it was the day it was filed. Changes land, and its names
and lines move, a landed change does part of it or all of it, another seed comes to say the same
thing, or its kind turns out wrong. The factory and autopilot open changes from seeds unseen, so a
stale one is built against code that isn't there. The pass checks only the seeds whose code moved,
and proposes, for each, what the entry should say now.

## 1. The facts

Run `groom` first, before any agent:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groom
```

It prints one JSON object, and writes nothing. For each open entry: what it cites (`cites`), the
commit its words were last true of (`baseline`), the changes closed since that touched what it
cites (`changes`), the cited names those changes edited (`names_touched`), what the base branch no
longer holds (`gone`), the changes whose intent names it (`named_by`), the open change that takes
it (`taken_by`), its `theme` and `priority`, and `moved`, whether any of those four holds
something. Beside them, `shared`, each path two or more seeds cite, then `themeless`, `themes`
with their counts, `unranked` (status's *Needs a decision*, less any with a priority) and
`open_milestones`.

A seed whose `moved` is false keeps its row as `keep` with no agent: nothing it cites changed.

## 2. The moved seeds against the code

Only the seeds whose `moved` is true are checked, each by an Explore agent, and every agent is
sent in one message, so they run at once. Give each its seed's entry, as Step 0's `entries`
printed it, its facts from `groom`, and the paths to start from: its `changes`' paths, and the
files its names are in now. Ask it, in a few lines with a path for each claim:

- whether the seed still describes something to build, and what a landed change already did;
- which of its names and lines moved, and where to;
- what building it would touch now, for the groups in step 4.

An agent's answer is a lead: look at a path it cites before a row rests on it.

A seed whose `taken_by` names an open change is named and left: no agent, no row but `taken by
<change>`. That change's close retires it, and the script refuses any edit of it.

## 3. One row a moved seed

Propose one of these for each moved seed:

- **keep**: it still holds as written.
- **reword**, an idea alone: the entry as it becomes, with the names and lines as they are now and
  what a landed change already did said, its id the same. A `[bug]` is never reworded here, nor a
  `[nit]`, whose lines are the review's: either is kept, or retired.
- **retire**, with its kind's reason and a line on why: an idea's `superseded`, `duplicate` or
  `declined`; a nit's `stale`, `duplicate` or `wontfix`; a bug's `duplicate`, `not-a-bug`,
  `wontfix` or `cant-reproduce`, as `/sdlc:bug` would retire it. `superseded` names the change
  that did it, `duplicate` the entry that says it.
- **retag**: the kind is wrong. It is shown and never written: the report names
  `/sdlc:bug --retag <id> <tag>`, since a bug needs a severity the person picks.

**A theme for each `themeless` id** not retired, moved or not: the closest word `themes` holds;
a new one, a word or short kebab-case phrase, only where none fits, shared by the entries it fits.

## 4. What to build together

From `shared` and the agents' answers on what each seed would touch, propose the seeds to build
together, as the autopilot planner groups them: seeds that touch the same files, and one that
needs another first. Take each group's command from the script, never worded by hand:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groom --group "<id> <id>"
```

Its `groups` gives each group's ids and the command `status` would name for them. A group is
shown, never stored: groups go stale as fast as the seeds do. Only where one seed must wait for
another is it written, as an `After: <id>` line on the seed that waits, which is a reword's
`Update` (an idea's alone, as above).

## 5. The table

Lay the rows out as one table, which `SKILL.md`'s Step 3 shows, followed by each entry as it
becomes and each retirement with its reason:

```
id             kind  action    theme     why
2026-10-24-1   idea  reword    —         `cmd_close()` is in closing.py now; 512 did the push half
2026-10-25-4   nit   retire    —         stale: the line it names went with 530
2026-10-26-2   idea  retag     —         a broken step, not an idea: /sdlc:bug --retag 2026-10-26-2 bug
2026-10-27-1   idea  —         —         taken by 588-reopen-drafts
2026-10-28-3   bug   keep      +drafts   no theme
```

Then the groups, each with its command. A seed `moved` false that gets a theme has a `keep` row;
any other is counted in a line under the table, not listed. With every row `keep` and no theme,
the table says so, and the groom is still recorded: status counts from the last one.

## 6. Needs a decision

Then a table of the `unranked` ids not retired, with no agent: each one's milestone
(`milestones`, else the open one it would fit, else none), its cost and value as its entry and
cited code show them (`unknown` where they don't), and its age.

```
id             title                 milestone  cost     value  age  priority
2026-10-29-1   Share drafts by link  M2 (fits)  S        high   40d
```

The groom never proposes a priority: the cell stays empty. The person gives `high`, `med` or
`low` at `edit a row`, or leaves it, and a `Priority:` line is written only where the person gave
it.
