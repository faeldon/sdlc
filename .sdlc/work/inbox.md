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

## [2026-12-20-6] [bug] A before-the-slow-gate person's step answered done reads as an answer the build doesn't follow

A builder's `- PERSON: [before build]` step is filed as a blocking `Before the slow gate: <step>` line with the options `done` and `not needed`. Once the person answers it `done`, `ask <NNN> --answered` says `rebuild` after the approver's decision, listing the line under `unbuilt` with `why: changed`, and the landing shows it as an answer the build doesn't follow. `unbuilt_answers()` counts every decided blocking line whose answer is neither the kept default nor `confirmed` as changed, unless a later `- BUILT:` line names it, and has no case for `BEFORE_BUILD_TEXT`. The only way past is a patch round with nothing to build. A before-the-slow-gate line answered `done` or `not needed` should never be unbuilt; one answered in the person's own words asking for a change first is still built as a direction.

Severity: med
Paths: plugins/factory/scripts/factory.py, scripts/factory_records.py
Issue: #482
Introduced by: 456-answers-built-before-landing
Theme: factory
Origin: host

## [2026-12-20-7] [idea] Find why the behaviour check and the builder stop as "never ran", and cut the commonest cause

The evidence check's "never ran" is still the commonest spurious stop: 47 of the window's 78, across 57 of 117 changes, 0.67 per change (down from 1.23). By role the behaviour check made 37 and the builder 29, but the figures give causes and roles apart, so it isn't known how much of never-ran falls on each. Split the never-ran stops by role and by what the cited command and the recorded call differed in, then fix the commonest shape the way 477 and 481 fixed theirs. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-8] [idea] The builder proves each new requirement's test can fail, and checks the lists its docs restate, before it hands back

Test and docs causes are more than half the window's rework: test $36.63 over 23 rounds and docs $21.94 over 25 rounds, 437 minutes, each paid as another Opus builder round. The test review's 74 important findings across 59 changes mostly say a requirement "has no test that would fail without it", and the docs review's mostly name a count or list the docs restate that the code changed (359 F14, F15). Have the builder break the code each new requirement's test covers and see the test fail, and compare each count or list its diff changes against the docs that restate it, before its report. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-9] [idea] The review names a new rule that misses an existing kind of line or state it reads

Escapes rose from 0.02 to 0.09 per change (11 of 117, all Tier 2 factory changes; 0.06 against 0.04 counted by close), and no finding in any escaping change's review names its bug. Most share one shape: a new rule over the ledger, a run's records or a change's stages, written for the kinds its change added and blind to one already there. 456 missed a patch round finished before the first landing (2026-12-20-4) and a `Before the slow gate:` line (2026-12-20-6); 378 numbered an added requirement over an existing one (2026-12-19-19); 377 read a command only in one position (2026-12-15-17). Add this bullet to `.sdlc/REVIEW.md`'s "The ways this repo's code fails":
- **A new rule blind to a kind already there.** A reading over the decision ledger, a run's records or a change's stages that handles the kinds its change added and not the ones that already exist: a `Before the slow gate:` line, a patch round done before the first landing, an added requirement's number, a command in another position. Name every kind the reader can meet, and test the rule on each.
Raised by the retrospective of 2026-12-20.
Theme: review

## [2026-12-20-10] [idea] Split the escape rate and rework links by how each change was approved and by plugin version

This window answered faster and spent less at Tier 1 while escapes rose from 0.02 to 0.09 and rework links from 0.04 to 0.08, but Claude Code, the models and the plugin all changed underneath, and every change was factory-built, so nothing says whether lighter approval let escapes through. Give the retrospective's escape and rework figures a split by `Sdlc-Landed` (person, auto, autopilot) and by plugin version at close. Raised by the retrospective of 2026-12-20.
Theme: retro

## [2026-12-20-11] [idea] A ready change's wait before its landing starts gets a timed cause of its own

Ready-and-waiting is 29% of a factory change's lead time (n 117), and 92% of it is "rest": no train, dialog, gate, slot or check was timed. It is the largest share of lead time with no cause, larger than the gate's 6%. Time the stretch from `stage: test` to the first landing step as a cause of its own (ready, no landing started), so the next retrospective can say whether it is the person's choice or something the factory could shorten. Raised by the retrospective of 2026-12-20.
Theme: retro

## [2026-12-20-12] [idea] Move the factory's machine slot and admission code into its own module

`plugins/factory/scripts/factory.py` grew from 10,784 to 15,285 lines this window, touched by 14 of the last 30 changes, and blame puts 18 later changes on 355-machine-budget's lines and 15 on 359-board-machine-waits'. The machine admission, slot, weight and reading code (the 355 to 475 chain) moves out into a module loaded and bound as `parking.py` and `holding.py` are, its tests along the same seam. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-13] [idea] Split `landing.py`'s train and patch-round code into modules of their own

`plugins/factory/scripts/landing.py` (5,385 lines, up 1,075) is in 3 of the 9 changes with an attributed escape (104, 139, 456) and 27 of the window's changes touched it. Its train loop and its patch-round handling move into modules loaded and bound as `landing.py` is, its tests along the same seam. Raised by the retrospective of 2026-12-20.
After: 2026-12-20-12
Theme: factory

## [2026-12-20-14] [idea] Rethink `scripts/factory_records.py`: one reader of a run's records, not pinned copies

`scripts/factory_records.py` was touched by 26 of the window's 117 changes, 12 of the last 30, and grew to 3,236 lines, because each record `factory.py` adds or changes needs its parsing copied there and pinned by `tests/test_modules.py`. Two copies of one rule drift (2026-12-20-6 was the same rule missing in both). Weigh a pure module of the record readers both scripts load by path, `factory.py` still never importing `sdlc.py`, against keeping the copies. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-15] [idea] REFERENCE.md and the factory README name the code's lists instead of restating them

`docs/REFERENCE.md` (17 changes) and `plugins/factory/README.md` (16) changed together in 13 of the last 30 changes, and the docs review's important findings are mostly a count or list they restate that the code changed, such as "six fields" where the code now names eight (359 F14, F15). Where a doc restates a list the code holds (`READY_CAUSES`, `IDLE_CAUSES`, the record names), point to the constant, or pin the restatement by a test. Raised by the retrospective of 2026-12-20.
Theme: docs

## [2026-12-20-16] [idea] Rethink AGENTS.md: the map holds detail it says belongs where its pointers lead

27 of the window's 117 changes edited `AGENTS.md`, most adding a clause to its factory paragraph, which now runs to well over a hundred lines of rules the map says live in `plugins/factory/README.md` and `factory.py`'s docstring. Cut the map back to the boundaries and the rules no one function shows, and move each rule's detail to the doc its pointer names. Raised by the retrospective of 2026-12-20.
Theme: docs

## [2026-12-20-17] [idea] Retire `sdlc-factory:spec` and `sdlc.py lookup`

Neither has run here for three retrospective windows, and none of the five host repos read shows a run of either, while all 58 Tier 2 changes this window got their spec through `/sdlc-factory:build`'s spec-writer. Retire both, each with a `.sdlc/deprecations.toml` entry, unless the change finds a caller the surface can't see (the intent skill's issue-fields step calls `lookup` when a host sets project fields). Keep `sdlc:spec`, `findings` and `next`, which hosts still run. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-18] [idea] Look again at the ten tests that drifted from the code they load

Ten test files load code that changed since the change that last touched them, each in 12 or 13 later changes: `tests/test_factory_docs.py`, `tests/test_factory_edits.py`, `tests/test_indicators.py`, `tests/test_output_checks.py`, `tests/test_patch_round.py`, `tests/train_driver.py`, `tests/test_config_resolution.py`, `tests/test_factory_depth.py`, `tests/test_factory_seed.py` and `tests/test_suite_shape.py`, most last touched by 456 or 458. Look again at each (merge, rewrite, move or delete it) in one change, whose review decides. The run times couldn't be read this time: the timed suite ran out its 600 s while three factory runs held the machine. Raised by the retrospective of 2026-12-20.
Theme: tests
