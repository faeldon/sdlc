# 780-a-landing-names-every-edit-it-finds — entries

Retire 2026-12-31-32: taken in by 780-a-landing-names-every-edit-it-finds

## [2026-12-31-48] [idea] A later patch round takes in a stopped round's uncommitted edits

Left undone by 780-a-landing-names-every-edit-it-finds, carried forward when it landed: A stopped patch round's tracked edits, left uncommitted on a put-back change (634), sit in the next round's `BASE-TREE`, so no later round counts them as its own: `unmade_edits()` names them until they are removed, as `_amend_record()` already refused them after the yes. Whether a later round should take a stopped round's edits in, as `_patch_wrote()` does for an untracked file, is a change of its own.
See .sdlc/work/780-a-landing-names-every-edit-it-finds/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-49] [idea] Read a patch round's paths from its DONE-TREE or snapshot, not the worktree as it stands

Left undone by 780-a-landing-names-every-edit-it-finds, carried forward when it landed: An edit made after a patch round opened still counts as that round's (`_patch_item()` reads the round's diff against the worktree as it now stands): it is named as `changed since its last review`, never as an unmade edit, and lands on the yes that names it. Reading the round's paths from its `DONE-TREE` (a train round's) or its snapshot would close that too.
See .sdlc/work/780-a-landing-names-every-edit-it-finds/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-50] [idea] Keep a proposal's `fixes_unknown` note across a killed run and a refused close

Left undone by 780-a-landing-names-every-edit-it-finds, carried forward when it landed: code: plugins/factory/scripts/landing.py:4358: A proposal's `fixes_unknown` note is kept only when this run gets through `close` and writes the train state. If the run is killed after close proposed the change but before `write_train`, the rerun takes the 'proposed already' path (`stand is not None`). That path records `proposed` from `--check` and waits, and no `fixes_unknown` is ever stored. The finishing run then has nothing to name, and the finishing close doesn't compute it again. The same loss happens when close proposes but exits non-zero, because the refusal emit drops `closed`'s note. Fix: in the already-proposed path, read `fixes_unknown` from close's record (or from `--check`'s output) into `mine`, and carry it on the refusal path too. Failure scenario: Register on GitHub issues, and the bug the change fixes is missing there. `land --close` runs `sdlc.py close`, which proposes the PR and reports `fixes_unknown`. The process is killed before `write_train`. The rerun records the proposal from `--check`, and the later merged run's JSON has no `fixes_unknown`, so the person is never told the bug's details were lost. (minor: the defect is real. Close stores the note nowhere (`closing.fix_trailers()` only fills the report it is handed), and the "proposed already" path and the refusal emit drop it. But both cases are rare: a kill in a window of a few lines, or a close that proposes and still fails. The only loss is a note in the final report; no run stops on it, and the `Sdlc-Fixes: … unknown` trailer is still committed. The fix suggested, reading it from close's record, has nothing to read today. Carry it to notes.md.)
See .sdlc/work/780-a-landing-names-every-edit-it-finds/notes.md in its commit.
Raised 2026-12-31.
