# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## The 22 changes that edited AGENTS.md since 579

From `git log --first-parent -- AGENTS.md` after `Cut AGENTS.md's Architecture section to a map
of pointers`, each with whether it would still have to edit the new file. Six would, each for a
change of rule (or *Commands*); none for a second copy of a list.

| Change | What it edited | Still edits the new file? |
|---|---|---|
| 726 | module list, the PR landing's module, the push bullet | no: Layout row, docstring, push test |
| 690 | module list, the release's module, the push bullet | no: Layout rows, push test |
| 686 | the PR landing's steps, autopilot's never-list, a push caller | **yes**, for autopilot's never-list alone, a list of rules the map keeps; the steps and the push no longer |
| 685 | the pull inside close's approval; close's merge after the pull | no: `pull_base()`'s docstring; *Closing* kept the rule |
| 682 | a direct landing: the PR steps, and a push to the base branch | **yes**: what may push to the base branch is a rule the map still says |
| 683 | a write before a WAIT (`pull-base`) | no: the tagged docstring |
| 681 | a write before a WAIT (the pull at `new`/`base`/`resolve`) | no: the tagged docstring |
| 676 | the skills that write (`survey`) | no: the test's gated list |
| 674 | a cache (`TESTS_READING`), in *Updates* and *Retrospectives* | no: the tagged constant |
| 646 | *Commands* (`pytest --static`) | **yes**: *Commands* stays as it is |
| 636 | who starts a `claude` session | no: `_claude()`'s docstring |
| 632 | a write before a WAIT removed (`cases`) | no: its tag goes with it |
| 627 | the factory's other `claude` runs | no: `_claude()`'s docstring |
| 614 | a train's paired rounds | no: the factory README |
| 616 | where the factory commits (`tune --commit`), the module list, the skills list | **yes**: a new place that commits is a rule the map still says |
| 603 | setup's nudge rule | no: `setup_nudge()`'s docstring |
| 589 | the register move's commit, a push caller | **yes**: a second code that commits the register is a rule the map still says |
| 597 | a factory build's plan is optional | **yes**: what `vet` requires is a rule the map still says |
| 590 | retro's register history, drops read from issues | no: `_register_history()`'s docstring |
| 581 | a train patches in place, the cases block | no: the factory README |
| 584 | a write before a WAIT (`spike`), the skills list | no: the tagged docstring, the test's list |
| 561 | `/sdlc:setup tune`'s reader | no: `retro.tune()`'s docstring |

## Found on the way

- The map's list of the skills that write had already drifted: it left out `autopilot`, which the
  test's gated list holds. Pointing at the test fixes it.
- *Writes before a WAIT* and *Updates* are now found by `git grep 'a write before its WAIT, by a
  named exception'` and `git grep 'a write with no WAIT, state like the main lock'`.
