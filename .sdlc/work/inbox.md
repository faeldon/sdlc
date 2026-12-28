# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-28-22] [bug] A read of a file outside the checkout waits for a machine slot

A read-only command an agent runs takes no machine slot (560), but only when every path it
names is inside the change's checkout: `slot_free()` judges paths by the acceptance checks'
read-only list, which refuses any outside it. So a builder's `cat /tmp/<log> | tail -5`,
peeking at its own check's output, takes a slot and waits behind CPU load ("cores reserved")
for minutes. A read should never wait for a slot, wherever the file is. Seen on 651's round 2.

Severity: low
Paths: plugins/factory/scripts/factory.py
Theme: factory

## [2026-12-28-23] [bug] A builder's own report is filed over by its closing message

When a builder writes its reply to the round's report path itself (`build/patch-<k>.md`) and ends
its session with a short message pointing at that file, `factory.py agent` files the closing
message over the report (`cmd_agent()` takes the last reply holding `## Evidence`, else the last
reply). The `- BUILT:` lines and the Evidence section are lost, `patch-verdicts` still reaches
`done`, and `status` then lists the change as `needs you: build answers <ids>`, so a second patch
round is spent only to rewrite the report. Either keep a report the agent wrote itself, or refuse
the step when the filed report lacks a `- BUILT:` line for an answer the round was given.

Severity: high
Paths: plugins/factory/scripts/factory.py
Issue: #658
Theme: factory
Origin: host

## [2026-12-28-28] [nit] unlink each wanted PNG before shooting, so a planted file can't stand in for a shot whose command wrote nothing

Raised by the security review of 651-reviews-run-where-they-catch, round 2: plugins/factory/scripts/factory.py:16004: unlink each wanted PNG before shooting, so a planted file can't stand in for a shot whose command wrote nothing

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 651-reviews-run-where-they-catch (contract)

## [2026-12-28-29] [bug] A landing files a nit its own patch round already fixed

When a patch round builds a fix for a nit that `carry` recorded (a reviewer's `- NIT:` line, or a
finding carried to the landing), the landing still lists it under "Agents' nits to file", keeps the
approver's `- SHOWN:` note about it, and close files it in the register. The nit is stale the
moment it lands and has to be retired by hand. Seen on 657: its patch round 1 fixed security F2
(`carry_impact()` and `IMPACT_PATH`), and the landing filed it as 2026-12-28-24, retired since as
stale. A patch round that builds a carried nit should drop it from what the landing files, or the
landing should leave out a nit whose finding a done patch round names.

Severity: low
Paths: plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py
Theme: factory

## [2026-12-28-31] [bug] The plugin's manifest says its artifacts live under work/

`.claude-plugin/plugin.json`'s `description` still says "numbered intent/spec/plan artifacts under
work/", but a change's folder has been `.sdlc/work/NNN-slug/` since the move to `.sdlc/`. The
description is what the marketplace shows a person deciding whether to install. The factory's
manifest has the same kind of drift: it names "code, security and test reviewers" and leaves out
the behaviour, docs, ui and ux reviewers, the arbiter and the marshal. Read either file's
`description` against README.md to see it.

Severity: low
Paths: .claude-plugin/plugin.json, plugins/factory/.claude-plugin/plugin.json
Theme: docs

## [2026-12-28-32] [idea] Take Dependabot's checkout v7.0.1 and setup-uv v10.4.2 bumps in both workflows

Dependabot proposes `actions/checkout` v4.4.0 → v7.0.1 (#223) and `astral-sh/setup-uv` v6.8.0 →
v10.4.2 (#346). Both were checked against how check.yml and gate.yml use them: no breaking change
reaches us, and each pinned SHA is the upstream tag's commit. #223 predates gate.yml and leaves its
checkout on v4.4.0, so take both as one change: bump each pin in both files, and add
`prune-cache: true` to each setup-uv step to keep the cache as small as before v9. Dependabot closes
both pull requests once main has the versions; the gate mirror then needs the new gate.yml.
Theme: ci
Raised 2026-12-28.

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
