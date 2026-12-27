# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-27-18] [idea] train put-back refuses naming the round's code edits, or carries them

Left undone by 614-train-patches-faults-together, carried forward when it landed: `train._put_back()` ignores `landing._amend_record()`'s refusal. A change whose train round left code edits outside its folder (a round stopped on its third red gate, or ejected while running) keeps `runs/land-step.md` dirty, and `git reset --keep` refuses: `--eject` exits "couldn't put <change> back", and `--stop` reports it as a problem (581's own running-round case asserts only its exit). This predates 614; 614's R11 test ejects before the builders run, so it never meets it. Worth a change of its own: refuse naming the round's edits, or carry them.
See .sdlc/work/614-train-patches-faults-together/notes.md in its commit.
Raised 2026-12-27.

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

## [2026-12-27-26] [bug] Board shows no step track for a decide after a mend, or a decided builder at work

A factory card whose builder raised a blocking decision right after a mend (`runs/step.md`: `STEP: decide`, `AFTER: mend`) shows no build › gate › review track, no round and no elapsed time: `_progress()` places a paused step by `AT.get(after)`, and `AT` has no `mend` key. While `agent --task decided` (or `direct`) then runs on the answer, nothing moves `step.md` off `decide`, so the card still reads as waiting on the person; only a running mend gets its own track (`_mend_progress()`). Expected: a decide after a mend paused at the mended role's step, with its round, and a running decided or direct builder shown current at the builder's step with elapsed time.

Severity: med
Paths: scripts/board.py, scripts/run_records.py
Issue: #637
Theme: board

## [2026-12-27-27] [nit] drop "the one place" from the `claude` sentence

Left undone by 636-unseen-cases-under-their-head, filed as a nit when it landed: docs: [context] plugins/factory/README.md:1984: The new text reads "`agent`, the one place it runs `claude` for a session, a seed's spec draft and autopilot's included". That still calls `agent` the one place and then lists seed-spec as included. The intent asks the docs to say `agent` and `seed-spec` are where it runs one, both through `_claude()`. Reword it to: "(`agent`, which runs `claude` for a change's session, and `seed-spec` for a seed's spec draft, both through `_claude()`)". The reworded clause must not say "the one place". Autopilot's agent is also covered if you keep it, as in AGENTS.md.
See .sdlc/work/636-unseen-cases-under-their-head/notes.md in its commit.

Theme: docs
Paths: plugins/factory/README.md, AGENTS.md
Cost: S
Value: low
Raised by: 636-unseen-cases-under-their-head

## [2026-12-27-28] [nit] drop "the one place" from the module docstring

Left undone by 636-unseen-cases-under-their-head, filed as a nit when it landed: docs: [context] plugins/factory/scripts/landing.py:18-21: The module docstring has the same contradiction: "`agent` (the landing tasks included, the one place the factory runs `claude`, a seed's spec draft … and autopilot's … among them …)". Reword it to say the factory runs `claude` only through `_claude()`, from `agent`, `seed-spec` (`cmd_seed_spec()`) and autopilot's (`cmd_autopilot_agent()`). Drop "the one place".
See .sdlc/work/636-unseen-cases-under-their-head/notes.md in its commit.

Theme: docs
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: low
Raised by: 636-unseen-cases-under-their-head
