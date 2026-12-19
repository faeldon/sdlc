# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-10-24-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding `main` locally, and only publish pushes. A team that
reviews through pull requests would want ship to push the branch and open a PR (its body carrying
`Closes #N`), close to wait for the merge on GitHub and then fast-forward from the remote, and the
PR's review to stand alongside ship's. An opt-in way of landing, not a default, and an exception
to "only publish pushes" made on purpose. It builds on the issue closing when its `Close` commit
reaches the remote. Raised 2026-10-24.
Theme: landing
Priority: low

## [2026-11-21-33] [idea] Autopilot levels 2–4: releases, retrospectives, direction

Beyond building (level 1): level 2 plans and cuts releases and files new seeds from what the
retrospective finds; level 3 runs the retrospectives themselves; level 4 proposes direction from
strategy, which only the person holds today. Hypothetical for now: context for how level 1's run
record, budget and summary should be built so later levels can reuse them.
After: 2026-11-21-32
Theme: factory
Priority: low
Raised 2026-11-21.

## [2026-12-20-1] [idea] An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen

`needs_of()` (`scripts/sdlc.py`) turns each open `- FINDING:` line into `read finding D<n>` (378 R9), so a change moves to Needs you on the board and in `status` while an agent's note waits to be read, though a finding stops nothing and asks nothing (476's D3, a builder saying why half its intent's Approach needed no code). A finding is information, never a decision: leave it out of `needs_of()`, so a change whose only open ledger lines are findings stays where its work puts it, and at `stage: test` with nothing else open reads as Ready and lands with no `/sdlc-factory:decide` first. The landing's question lists every unread finding, by id, who raised it and its words, as it lists the approver's `- SHOWN:` notes, and its yes records each as seen, in the ledger and on the change's commit, so landing it is acknowledging it. The approver never escalates on an unread finding alone, and `/sdlc-factory:decide` still offers one to a person who wants to answer it first.
Theme: factory
Raised 2026-12-20.

## [2026-12-20-2] [idea] Read `$'…'` words by ANSI-C rules in `_split()` and `_still_open()`

Left undone by 477-ansi-c-citation-matches, carried forward when it landed: `_split()` and `_still_open()` read a `$'…'` word as a `'…'` one, so a `\'` inside it (`$'it\'s'`) closes their quote early: a call holding one may be split at the wrong place, or kept whole as an open quote, and a citation of it read on past its line. The key (477) reads it right; the splitting doesn't.
See .sdlc/work/477-ansi-c-citation-matches/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-3] [idea] Keep a recorded call on one line when it holds a `splitlines()` break character

Left undone by 477-ansi-c-citation-matches, carried forward when it landed: A `$'\u2028'`, `$'\x85'` or `$'\x1c'` the harness decoded holds a character `str.splitlines()` breaks a line at, so the record writes the call over two lines and reads it back with a newline there. Rare; a citation of it would not match.
See .sdlc/work/477-ansi-c-citation-matches/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-4] [bug] The landing train stops at commit when a patch round finished before the change's first landing commit

A change whose patch round ended `done` before it was ever committed (476's, 2026-12-20) stops the train at its first step. `train --run` runs `land <NNN> --by person`, which makes the landing commit with the patch round's paths already in it but writes no vouched `build/patch-<k>.amended`. The next reading still finds `patch_unamended()` non-empty and names `commit` again with the train state unchanged, so the loop stops as "the step didn't take". A rerun's loop runs `land` a second time, whose `stage: shipped` branch amends the round in (`_amend_patch()`) and goes on, so the work isn't lost, but every such change needs the person to rerun the landing. `land`'s first commit should record each done patch round as amended (or `patch_unamended()` should count only rounds done after the landing commit), so one `land` call takes the step.

Severity: med
Paths: plugins/factory/scripts/landing.py
Introduced by: 456-answers-built-before-landing
Theme: factory

## [2026-12-20-5] [idea] Drop the fixed `gate_jobs` turn-count parameter from the factory's slot functions, after bug 31

Left undone by 475-retire-gate-jobs, carried forward when it landed: Once bug 2026-12-19-31 has landed, take the `gate_jobs` parameter out of `step_weight()`, `gate_turns()`, `slot_range()`, `slot_pick()`, `take_plan()` and `_use_text()` (and `factory_records.py`'s copies, and the `machine` dict's fixed key), with the pure tests that still pass a turn count (`test_gate_jobs_still_bounds_the_gates_at_once`, `test_gate_jobs_gates_fit_and_one_more_waits`, `HAND_TWO` in `tests/test_hand_gate.py`). It is always 1 now (spec, *Alternatives rejected*).
See .sdlc/work/475-retire-gate-jobs/notes.md in its commit.
Raised 2026-12-20.
