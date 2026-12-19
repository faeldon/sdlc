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

## [2026-12-19-34] [nit] Check for a gate park before `_gate_step()` removes `runs/parked.md`

Left undone by 468-park-under-outside-memory-pressure, filed as a nit when it landed: A gate attempt that isn't busy removes `runs/parked.md` whatever its step (`_gate_step()`), so it would also remove an agent park. They can't both be live, since an agent park stands only in front of a step that starts a session, but the gate could check `PARKED: gate` first.
See .sdlc/work/468-park-under-outside-memory-pressure/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 468-park-under-outside-memory-pressure

## [2026-12-19-36] [idea] Remove the gate-jobs shim before the next release

`/sdlc:release` refuses every version from 1.16.0 on while the deprecated `gate_jobs` key of `.sdlc/factory.toml` is still read: `.sdlc/deprecations.toml` says the gate-jobs shim is removed in 1.16.0, and the next release (1.15.0 to 2.0.0, with 428's major) is past it. Remove its readers (`_gate_jobs()` and `_machine()` in `plugins/factory/scripts/factory.py`, `_machine_at()` in `scripts/sdlc.py`), its `DEPRECATED_KEYS` entry and core's pinned `FACTORY_KEYS` copy as their comments say, its test `tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read`, the docs that still name it, and its `.sdlc/deprecations.toml` entry, and settle what a host that still sets the key is told once it is no longer read.
Theme: factory
Raised 2026-12-19.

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
