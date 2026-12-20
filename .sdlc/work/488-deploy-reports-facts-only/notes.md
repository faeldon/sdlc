# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Built

The deploy record holds `deploying` or `stopped` only; close holds `sdlc-deploy.<NNN-slug>.lock`
for the deploy's life; a timeout kills the deploy's process group. Departures from the spec's
design are listed in `plan.md`, *Departures from the spec's design*.

## Left

- [x] The board's deploy drawer, once its entry is gone, says `No open deploy for <change> now: → nit: 2026-12-20-32
  sdlc.py deployed cleared it.` An entry also goes when a rerun's deploy exits 0, so the sentence
  can name the wrong cause. `test_the_deploy_drawer_is_built_by_h` pins the wording, which this
  change kept; a neutral `No open deploy for <change> now.` would need that pin moved.
