---
name: status
description: Report the current state of this repo's change pipeline (.sdlc/work/ — what's open, at what stage, what's stalled) and recommend the single next action with the command to run. Use when the human asks what's in the SDLC backlog, where a change stands, what to work on next, or what's blocking something. Read-only — it never writes, and hands off to the change that builds a seed (/sdlc-factory:build with the factory enabled, else /sdlc:intent), /sdlc:spec, plan mode or /sdlc:ship. Not for the repo's drift scans; that is /sdlc:health.
argument-hint: "[change id, e.g. 003 — omit for the whole pipeline]"
allowed-tools:
  - Read
  - Grep
  - Glob
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet *)'
  - 'Bash(echo *)'
disable-model-invocation: true
---

# Status — where the pipeline stands, and what's next

Stage-agnostic read of `.sdlc/work/`, per the repo's change process. Answers two questions and stops: **what is
open**, and **what should happen next**.

**This skill is a budget, not just a report.** It exists because answering this from scratch costs
thousands of tokens — re-reading the process doc for the stage model, the review for what
shipping involves, and several `intent.md` files to see what each change is waiting on. Everything
needed to answer the common case is in Step 1's output plus the tables below.

**Do not read the process doc, the review, `.sdlc/work/inbox.md`, or any `intent.md`/`spec.md`/`plan.md`**
— not "for context", not "to be thorough". Step 1 is the whole input. The one exception is Step 4.

**Read-only.** Never write an artifact, never edit frontmatter, never advance a `stage:`, never
scaffold a folder, and never start implementing whatever it recommends. It reports and hands off.

## Step 1 — Collect the facts (one call, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status && \
echo "── check ──" && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet --strict; echo "vet exit: $?"
```

Run it from wherever the session is: `status` lists the open changes in every worktree, each
from its own branch, and the main checkout's.

That is the entire input. `sdlc.py status` already gives id, tier, stage, age in days, which
artifacts exist, the title, and the counts of undone items and unresolved open questions — don't
go looking for any of it elsewhere.

**Each open change's line ends with when it was last touched**: `· touched 12m ago`, from its
branch's own last commit and its worktree's changed files. One untouched for a day reads
`· quiet, touched 2d ago`. A change that isn't quiet is **in flight**: a session is most likely on
it already, so it is never the recommendation. A factory run its supervisor stopped reads
`· stopped, touched 12m ago`, with a `⚠` line per problem and a `→` line, the step that moves it on,
under its title: it is neither in flight nor merely quiet, but waiting on the person.

**The open changes come under the board's states**, in its order: `■ Planned`, `■ Designing`,
`■ Building`, `■ Ready` and `■ Landing`, each with its count, an empty one alone. They are the
board's columns by the same rule, so a change is under the heading its card is in. `Landing` holds
the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line (`→
/sdlc-factory:land NNN` for one a stopped train put back), and a factory landing in flight.

**`■ Stalled`, when it shows, sits just above it**: each factory change left idle at a step its
supervisor owes, with nothing running on it, and under it `stalled at <step> for <n> minutes:
/sdlc-factory:build NNN`, the command that takes the step. Quote it as it is.

**`■ Needs you` is the last section**, the board's last state: each change waiting on the person,
its line and under it a `needs you:` line saying what it waits for (`decide D2, confirm 3
defaults`, `stopped: fix its cause and rerun`, `approve its spec`, `read the escalation`, `fix: …`),
or `nothing`. It is the answer to "what needs me?": quote it, never re-derive it from the lines
above. An escalated change it leaves out has had every question answered and is ready to land.

**`■ Next up` is what comes after the open changes**, so you never need `.sdlc/work/inbox.md`, the nits
register or the direction doc to answer "what's next". The script collects candidates from them
and orders them by a fixed rule: entries marked `Priority: high` first (`priority high · …`), then
`bug` entries, then each open milestone's next grouped seed (`M1 (…)`), then the next seed in a
series (`next in series after "…"`), then cost-`S` nits by theme (`nits`), then every other idea
(`idea`), and entries marked `Priority: low` last. The list comes in two groups: **`Ready to
build`**, what a person or a review already weighed (marked high, bugs, milestone and series
seeds, nits), then **`Needs a decision`**, the seeds no one has ranked, its low ones counted
(`(16 low)`): whether those are worth building at all is the person's call, never yours. Ten
lines are shown across both, ready first, each with its reason, its
`[theme]` when it has one, and the command that starts it: `/sdlc-factory:build` with the entry's
id when the factory is enabled, which opens and builds it behind one question, else `/sdlc:intent`
with it; a seed neither can open names its fix instead (`/sdlc:setup`, or the entry's `Issue:`
line to fix), and one another seed's draft holds says `held by seed <lead>'s draft`, which is no
command to recommend: recommend the lead's line instead, which takes the whole draft. `status
--all` lists every candidate, grouped by theme, and under a theme holding two or more open
entries, one an idea or a bug, the command that takes them as one change (less what a draft or an
open change already takes). Recommend the command `status` names, as printed, never one you
choose. A seed already being built, or waiting on
an earlier seed in its series, is left out; the counts of those waiting and of those being built
come after the list, and `status --all` lists each one being built with the change that builds it.
`Themes:` counts the open entries of each theme by kind, best-ranked theme first and `(no theme)`
last: a theme is work that can be taken on together. With five or more ideas and bugs lacking a
theme, a line says so and names `/sdlc:idea --themes`, which proposes them all behind one approval:
mention it when `(no theme)` is most of the list. The lines below say which milestone has
nothing left in its groups, and which `After:` lines can never be met (`⚠`).

**The `~` markers in the artifact column are load-bearing.** `sdlc.py new --tier 2` scaffolds
`spec.md` and `plan.md` from the plugin's templates, so a change whose spec and plan are still
empty forms would otherwise be indistinguishable from a written one. `status` marks each unwritten
artifact — `intent plan~ spec~`. Treat a `~` artifact as absent. `vet --strict` stays quiet about
these at `stage: plan` deliberately (a tool whose own `new` produced something that instantly failed
its own check would teach you to ignore the check), so `status` is the only place they surface —
don't re-derive them by grepping for template placeholders, which invites a second threshold that
disagrees with the tool's.

The open-questions count keys on this repo's convention for closing one: strike the bullet and say
how it went (`- ~~Question?~~ Resolved: ...`), as the intent template prompts. A question closed in
prose without the strikethrough still counts, so read the number as a ceiling.

If `check` reports `.sdlc/work/ is gitignored`, or an `ignored` problem naming a rule that ignores
part of a change's folder, the repo isn't set up for the plugin: recommend
`/sdlc:setup`, which says what else is missing, and stop. `/sdlc:intent` would be refused.

If `.sdlc/work/` doesn't exist or `status` reports nothing open, say so plainly, skip Step 2, and pick
from Step 3's precedence: unpushed work, a `priority high` line, a due release, retro, then
`Next up`, and
`/sdlc:intent` only when none of those apply.

**`■ Unpushed` is landed work the remote doesn't have**: closed changes on `main` past its
remote-tracking ref, with the issues a push closes, once there are `git.nudge_after_changes` of
them. Read locally, so it is as fresh as the last push or fetch. It appears when close's push is
off or failed; `/sdlc:publish` pushes them.

**A release is recommended only when it is due**: `■ Release due` names why (a major change,
`release.due_after_changes` changes of minor impact or higher, or the oldest unreleased close
`release.due_after_days` old). Below that, the `Unreleased` line says `not due` and how far off
it is; `/sdlc:release` still works whenever the person chooses.

## Step 2 — Map each open change to its next action

Read the stage and tier off the status line; look up the action here. No other source is needed.

| Stage | Tier 1 next action | Tier 2 next action |
|---|---|---|
| `plan` | Build it — plan mode, then implement | `/sdlc:spec NNN` — resolve the open questions first (even if a stub `spec.md` already exists) |
| `design` | *(shouldn't occur — Tier 1 skips design)* | Plan mode against `spec.md`, save as `plan.md`, set `stage: build` |
| `build` | Implement, then `/sdlc:ship NNN` | Implement, then `/sdlc:ship NNN` |
| `test` | `/sdlc:ship NNN` | `/sdlc:ship NNN` |
| `ship` | `/sdlc:ship NNN` | `/sdlc:ship NNN` |
| `shipped` / `dropped` | Nothing — it's closed | Nothing — it's closed |

**Required artifacts by tier** — a change missing one of these is stalled, whatever its stage says:

| Tier | Needs | If something's missing |
|---|---|---|
| 0 | nothing — no folder at all | — |
| 1 | `intent.md` (its **Approach** section stands in for spec and plan) | Fill in the Approach section |
| 2 | `intent.md` + `spec.md` + `plan.md` | `/sdlc:spec NNN` for the spec; plan mode for the plan |

`sdlc.py vet --strict` is the authority on mismatches. If it exits non-zero, its problems outrank
everything in this table — lead the report with them.

**Flags worth calling out**, in this order:

- **`vet --strict` problems** — a declared stage with no artifact to back it, or an orphan
  `[building]` idea. Always first.
- **Age.** The signal worth watching: an intent sitting at `stage: plan`
  for weeks is an unmade decision, not a queued task. Flag anything ≥ 14 days old, and say that's
  what it means rather than nagging about it.
- **Unresolved open questions on a Tier 2 at `stage: plan`** — that is exactly what `/sdlc:spec` is
  for, so it strengthens the recommendation. On a Tier 1 they're informational; Tier 1 ships with
  them open.
- **Stub artifacts** — a Tier 2 whose `spec.md` or `plan.md` carries a `~`. Say "scaffolded, not
  written", never "has a spec".

## Step 3 — Report

Compact. The status output has already been printed to the human; do not re-list every change line
by line. Give them what the tool didn't:

1. **One line of shape** — how many open, how many of them in flight, where they're bunched (e.g.
   "4 open, 3 in flight, the quiet one at `stage: plan`").
2. **Problems**, if `vet --strict` failed. Otherwise skip the heading entirely.
3. **Recommended next** — one item, a quiet open change (`NNN-slug`) or a `Next up` line, with a
   sentence on *why it's the one* (unblocks others, smallest, oldest, already half-built, the
   milestone it moves, marked high) and the exact command to run.
4. **Runners-up** — at most two, one line each. One may be a theme from `Themes:` when its entries
   would go well together as one change.

Pick the recommendation on this order of precedence, stopping at the first that applies. An open
change in flight (marked neither `quiet` nor `stopped`) is never picked: say it's in flight in the
shape line.

1. Anything `vet --strict` flags as broken — fix the pipeline before extending it.
2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it; a `→
   /sdlc-factory:land NNN` line, a change a stopped train put back, lands through the factory.
3. A `stopped` change, or a quiet one already at `stage: build` or later — finish what's started
   before opening more. A stopped one's command is its own `→` line, and its `⚠` lines are the why.
4. A quiet change others are declared to depend on: nothing that reads a thing can be built, or
   pointed at it, until the thing exists.
5. `Unpushed` — `/sdlc:publish`, from the main checkout: landed work on one machine alone is work
   that can be lost, and the issues it closes still read as open.
6. A `Next up` line marked `priority high`, bug or idea — its own command: urgent work goes before
   a release.
7. `Release due` — `/sdlc:release`, from the main checkout. An `Unreleased` section that says
   `not due` is a batch still filling: mention it only as a runner-up when the person asks.
8. `Retro due` — `/sdlc:retro`, which also settles a milestone with nothing left in its groups.
9. The first `Ready to build` line, else the first `Needs a decision` line — its own command.
   Runners-up come from the lines after it.

With none of these, recommend `/sdlc:intent`, which starts a change from the person's own words. Don't invent work to fill the report.

**When `status` printed `■ Setup`, the report's last line is that line, as printed.** It says the
repo's setup has something to draft since the plugin it last recorded. It is not a recommendation,
and it changes nothing in the order above.

## Step 4 — Only if asked: one change in depth

If the human names a change ("what's 004 about?", "why is 002 stuck?"), read **only** that folder's
`intent.md`, and its `spec.md` only if the question is about design. Summarize Problem, Outcome, and
what it's waiting on. Still no writing, and still no process doc.

## Not this skill's job

- **The repo's drift scans** — whatever its configured scan command checks. That's
  `/sdlc:health`, which runs it. A different pipeline entirely; say so and point
  there rather than running it.
- **Doing the work.** Recommending `/sdlc:spec 002` is the deliverable. Running it is the human's
  call.
