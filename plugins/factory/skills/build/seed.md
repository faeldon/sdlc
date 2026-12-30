# Build — a seed group

Read when the arguments are one or more register ids (`YYYY-MM-DD-N`) rather than a change. Its
first section takes the place of `SKILL.md`'s Steps 0 and 1; Step 2's question is `SKILL.md`'s, and
its answers for a seed are *The seed's answers*, below; its last section opens the change at the
start of Step 3.

## A seed — opened and built behind the one question

The ids are one group, opened as one change. The first is its lead: `<folder>` below is
`.sdlc/reports/seeds/<id>/`, which holds the whole group's drafts and ignores itself, and every
command after `seed` takes the lead alone (`<id>`). The path makes no worktree, branch, issue,
commit or number before the yes: `open-seed` does all of that after it. There is no `fresh`: the
spec is drafted in the main checkout, on the base branch.

**S1. Prepare it** (mechanical, no confirmation needed):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> [<id> …]
```

With `--without-spike` among the build's arguments, or on a `go on` (below), add it to `seed`'s.

**If there are refusals, show them and stop.** Show each of `warnings`. The entries' text is in
`<folder>/entry.md`.

**With a `spike_offer`, `seed` wrote nothing: say the offer and end the turn**, before S2, so no
intent is drafted and no spec-writer runs. The seeds' notes ask for a spike, a question only trying
can settle. Name each entry's question, what would settle it (`settles`) and its `command`, which the
person runs from the main checkout in a session of their own, never this one. Say that
`/sdlc-factory:build <ids>` after the spike brings in its findings, and that replying `go on`, or
running `/sdlc-factory:build <ids> --without-spike`, builds without the spike. This asks nothing:
there is no dialog, and the build's one question is still Step 2's. On `go on`, run S1 again with
`--without-spike`.

**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read
`<folder>/entry.md` and the code it names, the process doc's tier table (propose the tier, and say
why in a sentence), and, with `outcomes`, the product doc, to propose `serves:`, `- **Moves O<n>:**`
lines included. For a group, one Problem covers every entry.

`Write` it to `<folder>/intent.md`, in the intent template's shape (`intent_template`): frontmatter
with `id: NNN`, kept as it is until `new` claims a number, `slug:`, `tier:`, `stage: plan`,
`depends_on:` (`seed`'s `depends_on`, as given, `[<n>, <m>]`, left empty for none: never work the
numbers out yourself), `serves:` (only with a product doc), and `origin:`, `idea:` (bare for one,
`[<a>, <b>]` for several, left empty for none), `closes:` and `fixes:` from `seed`'s fields; then
`# NNN — <title>`, `## Problem`, `## Outcome`, `## Adds or removes` (what it adds, and whether
removing something underneath would do instead), and for a Tier 1 `## Approach`, every section
filled.

With `nits`, a Tier 1's Approach holds a `Nits taken in: <id>, <id>.` line naming every one, and a
Tier 2's Problem names each nit id. Beyond the group's, take in only those `seed`'s `offered_nits`
names, on that same line: for a Tier 1, those of cost `S` or of the change's own theme whose path
the change will edit; for a Tier 2, none, since the spec-writer is offered them.

**The design notes.** `seed` starts `<folder>/notes.md` from the notes filed with the seeds: with
`notes.exists`, `Read` it before drafting the intent. The line under each heading says whose word it
is, a discussion with the person or a supervisor's reading, and stays as it is. When the seed was
discussed with the person beyond what its entry and those notes say, add that before S3 and S4, in
prose, under a heading and the line `> From a discussion with the person on <today's date>.`: the
decisions and why, the options turned down and why, examples, and the person's words where they
matter. The intent holds the conclusions; the notes hold what the spec-writer would otherwise never
see. A seed with nothing filed and nothing discussed has none.

**S3. For a Tier 2, draft the spec**, in the background, and end the turn
(`<id>: spec-writer started`):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <id> --task spec
```

When it exits, check the draft, in `<folder>/runs/`, as Step 1 does, with `--recheck` once.

**A Tier 2 that waits skips S3.** When `seed`'s `depends_on` is non-empty and the group holds no
nit, go straight to S4: its question offers the hold, and the spec is drafted when the hold is
released, so it never goes stale behind the wait. A group with a nit runs S3 as usual.

**S4. Ask for the run:**

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <id> --for build
```

On refusals, show them and stop. Its one write is `<folder>/shown`, the hashes of what it showed:
`open-seed` refuses when any changed after it. Then show, naming the seeds: the draft intent, its
`serves:` and `origin:` lines each with where it came from in a comment
(`serves: [O3]  # proposed from <id>: O3 (Few stops)`, `origin: self  # proposed from <id>` or
`# inferred`); with `notes.exists`, the design notes whole, each part named by its own source line;
for a Tier 2 with a spec draft, the draft and its questions; then the run, as Step 1 shows it for a
change. A seed's `preview` puts the drafts first, so when it ends in "… more lines" the run is what
it cut: show `details` whole and each role's model from `models_at` instead. Say that the only spend
so far is the spec-writer's run, or none with `hold_only`, and that nothing exists yet but the seed
folder. Then ask Step 2's question.

**The seed's answers.**

- `edit the intent`: take the person's words, rewrite `<folder>/intent.md`, and for a Tier 2 with a
  spec draft also send the spec-writer the change, as a revision, with the words `the intent was
  edited: <their words>`; then run S4 again. It may correct `<folder>/notes.md` too, as the person
  says, and then the revision's words add `; the design notes were corrected: <what changed>`. With
  `hold_only` there is no spec draft to revise, and no spec-writer runs.
- `revise a requirement`: as Step 2 says, with the line in `<folder>/decisions.md`.
- `change the tier`: edit `tier:`, adding or removing the Approach; going to Tier 2 runs S3, going to
  Tier 1 leaves the spec draft unused; then S4 again.
- `draft the spec now` (offered when `hold_only`): run S3, then S4 again.

The draft `intent.md`, `<folder>/notes.md` and `<folder>/decisions.md` are the only files this
session writes before the yes, all in the seed folder, each deciding nothing. **A no** (a dismissed
dialog, a typed no, or `no` on a Tier 1) removes the seed folder and nothing else; the seed and the
notes filed with it stay:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> --discard
```

## Step 3 — open the change

**For a seed, first open the change** the yes approved, with `run_in_background`, since the repo's
`commands.worktree_setup`, which it runs when the question named it, can take minutes:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
```

When it refuses, show the refusal and stop. Otherwise show the setup's result, and a failed one
(`setup_ok` false) with its exit and output, then carry on; a failed `sync` and any `notes_failed`
are reported, not a stop either; its `pull`, when set, is `new`'s line for the base it pulled
from the remote's first: relay it. A stop part way is finished by running it again. From here the
change is `<NNN>`, `change`'s number: carry on with `SKILL.md`'s Step 3, from its spec draft's
`write-spec`, as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s
`head` as every `verdicts`'s `--head`, and with the yes's words, if any, written into the change's
`decisions.md` now.
