# Product

> What the sdlc plugin is for, and the outcomes it is after. Every change names the outcomes it
> serves on its intent's `serves:` line (or `none`), and `/sdlc:retro` scores each one. The plugin
> reads only the `- O<n>.` lines; the rest is for people.

## Users

People who run the plugin in their own repos with Claude Code: usually one person or a small team,
approving every stage themselves, often with several changes open at once. They didn't write the
plugin and won't read its code; they read the skills' questions and what lands in their repo.

## Problem

Claude Code will happily change a repo with no record of why, no design anyone approved, and no
review before it lands. A process that fixes that by adding paperwork gets abandoned. The plugin's
job is to make each change's why, design and review checkable, in the host's own repo, at a cost
the person running it keeps paying.

## Principles

How the plugin is built, above any one outcome. A change that goes against one says why.

- **The saddle, not the steering.** Keep what controls what the model may do: the person's yes at
  each stage that writes, the named pushes, the records ledger, risk read from the base branch.
  Remove what dictates how it thinks or organises its work.
- **Facts and tools over instructions.** Where a model keeps missing a step, give it the facts or a
  tool that makes the step plain, not more prose telling it to take it.
- **Claude Code's own first.** Where a built-in covers the job, use it: background sessions and
  `claude agents`, messages between sessions, worktrees, plan mode. Keep a script only where it is
  a guard: a refusal, a vouched record, a permission.
- **Delete before adding.** Each new model is a prompt to remove scaffolding. A change that adds a
  prescription says why a fact, a tool or a built-in wouldn't do.

## Outcomes

- O1. **First closed change.** A repo that has never seen the plugin gets from `/sdlc:setup` to its
  first closed change without editing anything the plugin wrote. Measured by:
  `tests/test_adoption.py` passing, and issues filed against setup, `new` or close per release
- O2. **Nothing lost.** No host loses a change's work or gets one number twice. Measured by: issues
  reporting either, which stays at zero
- O3. **Few stops.** Each change stops its person at the gates its tier passes and at most one
  more (Tier 1 by hand: intent, ship and close, plus plan when plan mode ran; Tier 2: intent, spec,
  plan, ship and close). Measured by: the stops above that target close records per change, by
  tier and way of running
- O4. **Evidence-led direction.** A retrospective sets direction from evidence about the product,
  not only process counts. Measured by: the share of direction goals that cite an outcome and the
  evidence behind it
- O5. **Light footprint.** The plugin costs a host little: each skill run reads only what it needs,
  and a change's review reads only the code the change touches. Measured by: each skill's
  `SKILL.md` tokens, and the median tokens read and agent minutes per stage per change, per release
- O6. **Trusted autonomy.** A factory-built change stops its person only for what needs them, and
  escapes no more often than one built by hand. Measured by: stops above target and the escape
  rate, factory against manual, per window
- O7. **Simple harness.** The plugin dictates less with each release: what it says to the model
  shrinks, and what Claude Code does itself is no longer done by the plugin. Measured by: the
  tokens of every SKILL.md, side file, agent prompt and orienting.md per release, and the plugin
  parts replaced by a built-in

## Bets

- Prose skills behind narrow `allowed-tools` and one WAIT each hold up in repos the tests have
  never seen. The adoption test and issues from hosts are what would break this.
- People will keep the tiers honest: most changes are Tier 1. A tier mix drifting to Tier 2 says
  the overhead is too high, or the tier rule is wrong.
- The factory saves stops without costing trust: people approve its runs as readily as their own
  builds.
- Removing a prescription costs no rise in escapes, rework or stops. The retro's figures after each
  removal are what would break this; a removal that moves one the wrong way is put back.

## Horizon

**Autopilot levels 2 to 4: releases, retrospectives, direction.** Beyond building (level 1):
level 2 plans and cuts releases and files new seeds from what the retrospective finds; level 3
runs the retrospectives themselves; level 4 proposes direction from strategy, which only the
person holds today. Context for how level 1's run record, budget and summary are built, so later
levels can reuse them.
