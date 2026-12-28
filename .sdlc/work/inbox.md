# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-28-33] [bug] A remote round check books ten local cores it never uses

An agent's `factory.py check` with `round_remote` set is booked as a `remote` command, at the 90th
percentile of past `remote` rows. Those rows are split: about 0 cores when the gate ran on the
mirror, about 10 when it fell back to this machine. So every round check books about 10 of 18
cores before it weighs where to run, even when it then runs remotely and uses none. A second
check, and every lighter command behind it (no step overtakes one waiting for cores), waits
"cores reserved" on an idle machine. Seen 2026-12-28: 660's remote check held 10.2 cores at
load 3.0, and 661 and 659 waited behind it. The check's remote leg should take no slot, as a
read takes none; whichever way it ends up running here (weighed local, or a 75 falling back)
books the local suite's cores at that moment, waiting for them then.

Severity: low
Paths: plugins/factory/scripts/factory.py, plugins/factory/scripts/machine_pool.py
Theme: factory

## [2026-12-28-34] [idea] A wait in the gate queue says which kind of wait it is

The gate queue (status and the dashboard) shows one of four causes, "slots full", "memory
pressure", "cores reserved" or "cause unknown", each hiding several waits. Record the specific
kind, its numbers and who holds things up on the ticket, in a field older readers ignore, and show
it. Slots: pool full (name the holders), a gate's share not free, the agents' room full, the gates'
turn held, behind a step in line, the turn kept for a gate waiting for cores. Memory: the
factory's steps, a process outside them (named), critical, unattributed. CPU: booked, busy,
stalled, behind a step owed cores. "Deciding" before the first check. Decide "behind in line"
before memory and CPU, so neither is blamed for a step that waits its turn. Each row also names
its step (round check, landing gate, fallback, review, small command) and why it is urgent (marked
or aged). Only the gate queue: holds, parks and locks shown elsewhere are out of scope.
Theme: board
Raised 2026-12-28.

## [2026-12-28-35] [nit] Carry the light listing in train tests that overwrite config.toml whole

Left undone by 659-tidy-after-trimmed-reviews, filed as a nit when it landed: Tests that overwrite `.sdlc/config.toml` whole after `_repo()` (`_commit(root, {".sdlc/config.toml": ...})` and friends) drop the light listing and run at the full depth, as before this change; each could carry the listing too, if the suite is to read light throughout.
See .sdlc/work/659-tidy-after-trimmed-reviews/notes.md in its commit.

Theme: tests
Paths: tests/test_train.py
Cost: M
Value: low
Raised by: 659-tidy-after-trimmed-reviews

## [2026-12-28-36] [idea] Next up box skips seeds a draft holds

Left undone by 661-register-shows-what-is-free, carried forward when it landed: The drawer's Next up box (`register()`'s `next`, `next_up()`'s `items[0]`) can still name a ready idea or bug a seed draft holds: `items` leaves out only taken nits (the `nits` rule), not a draft's ideas. Out of this change's scope; a later one could skip taken ids in `items` too.
See .sdlc/work/661-register-shows-what-is-free/notes.md in its commit.
Raised 2026-12-28.

## [2026-12-28-37] [bug] A landing that can't reach GitHub closes changes without archiving them, and says nothing

When close starts and GitHub looks unavailable (`gh` not on PATH, or no github.com remote in
`git remote -v`), a base branch with `[archive] target = "github"` treats it as nowhere to archive:
close lands the change and writes a Close commit with no `Closes #N`. The issue stays open at its
first `stage:` label for good. The factory's train never reads close's `archive.kept_because`, so a
landing yes covers the skip unseen, and nothing later notices an open issue whose change has landed.
Fourteen did this between 2026-12-12 and 12-17 (#340–#407), and were closed by hand on 2026-12-28.
To see it: land a change with `gh` off PATH; its Close commit has no `Closes #N` and its issue stays open.

Severity: high
Paths: scripts/closing.py, plugins/factory/scripts/train.py
Theme: landing
