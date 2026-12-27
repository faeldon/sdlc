# 632-landing-runs-once-on-the-yes — entries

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
