# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-27-18] [idea] train put-back refuses naming the round's code edits, or carries them

Left undone by 614-train-patches-faults-together, carried forward when it landed: `train._put_back()` ignores `landing._amend_record()`'s refusal. A change whose train round left code edits outside its folder (a round stopped on its third red gate, or ejected while running) keeps `runs/land-step.md` dirty, and `git reset --keep` refuses: `--eject` exits "couldn't put <change> back", and `--stop` reports it as a problem (581's own running-round case asserts only its exit). This predates 614; 614's R11 test ejects before the builders run, so it never meets it. Worth a change of its own: refuse naming the round's edits, or carry them.
See .sdlc/work/614-train-patches-faults-together/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-19] [nit] reword "the one place `factory.py` runs a `claude` session" to include `seed-spec`

Left undone by 627-sweep-sees-live-sessions, filed as a nit when it landed: AGENTS.md and the factory README say `agent` is the one place `factory.py` runs a `claude` session, but `seed-spec` (`cmd_seed_spec()`) runs `claude -p` too. That predates this change, so the sentence is left as it was on that point.
See .sdlc/work/627-sweep-sees-live-sessions/notes.md in its commit.

Theme: docs
Paths: AGENTS.md, plugins/factory/README.md
Cost: S
Value: low
Raised by: 627-sweep-sees-live-sessions

## [2026-12-27-23] [bug] Autopilot's landing runs acceptance checks before train --begin, so one far-behind change stops its whole train

`land_batch()` in `autopilot.py` runs `factory.py accept` for each change, then `train --begin
--by autopilot`, which brings a far-behind change up to date (`_bring_up_behind()`), so that run
no longer covers its tree. `train --run` stops at the change's `commit` ("needs accept run before
its commit"), a step autopilot can't take, and `train_ran()` ends it with `train --stop`, putting
back and holding every change not yet landed: a check is spent, and the rest of the train waits on
the person. Autopilot should run each change's checks once, after `--begin`, on the tree that lands.

How to see it: let autopilot land a batch holding a change `land-check` marks `behind`, with
acceptance checks; its train stops at that change's commit, and every later change is held.

Severity: med
Paths: plugins/factory/scripts/autopilot.py
Introduced by: 415-landing-follow-ups-ignore-retry-and-behind
Theme: landing

## [2026-12-27-24] [nit] name the change and way on in the all-left-out bring-up refusal

Left undone by 632-landing-runs-once-on-the-yes, filed as a nit when it landed: When `train --begin` leaves out every change, a bring-up's refusal is said without its change's name or way on (`couldn't be brought up to date on main: …`), while a change left out over its skills' cases is said as `<NNN-slug>: <reason>: <way on>`; naming the change and way on for the bring-up too would make the two read alike.
See .sdlc/work/632-landing-runs-once-on-the-yes/notes.md in its commit.

Theme: style
Paths: plugins/factory/scripts/train.py
Cost: S
Value: low
Raised by: 632-landing-runs-once-on-the-yes

## [2026-12-27-25] [nit] `unseen_cases()` matches result lines against the change's whole recorded block, not just the items under its `Skills' cases` head; restrict it with `block_items()`

Raised by the security review of 632-landing-runs-once-on-the-yes, round 1: plugins/factory/scripts/landing.py:2935: `unseen_cases()` matches result lines against the change's whole recorded block, not just the items under its `Skills' cases` head; restrict it with `block_items()`

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 632-landing-runs-once-on-the-yes (contract)

## [2026-12-27-26] [bug] Board shows no step track for a decide after a mend, or a decided builder at work

A factory card whose builder raised a blocking decision right after a mend (`runs/step.md`: `STEP: decide`, `AFTER: mend`) shows no build › gate › review track, no round and no elapsed time: `_progress()` places a paused step by `AT.get(after)`, and `AT` has no `mend` key. While `agent --task decided` (or `direct`) then runs on the answer, nothing moves `step.md` off `decide`, so the card still reads as waiting on the person; only a running mend gets its own track (`_mend_progress()`). Expected: a decide after a mend paused at the mended role's step, with its round, and a running decided or direct builder shown current at the builder's step with elapsed time.

Severity: med
Paths: scripts/board.py, scripts/run_records.py
Issue: #637
Theme: board
