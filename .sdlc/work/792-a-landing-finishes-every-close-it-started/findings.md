# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] `land NNN --close` on a member the train recorded `landed` goes straight to `_finish_landed()`.

plugins/factory/scripts/landing.py:4154: `land NNN --close` on a member the train recorded `landed` goes straight to `_finish_landed()`. That skips `_close_guards()` (the step recorded, the landing made the person's, the resolution rule) and never confirms the change's `Close` is on the base. If the base no longer holds it, `sdlc.py close NNN` does a whole fresh merge and `Close` commit outside the train's gate. Fix: refuse in `_finish_landed()` unless `closed_on_base()` or `close_on_trunk()` finds the change's `Close` commit and its worktree stands. Failure scenario: A train member has `landed` in its state, the person rewinds the local base, and the worktree remains. `/sdlc-factory:land NNN` (or the loop's `finish`) runs `close --check` and then `close NNN --approved ...`. Close sees an unmerged shipped branch and lands it again, with no gate on the new tip.

Evidence: plugins/factory/scripts/landing.py:4154
Class: code review, round 1
Disposition: wrong
Reason: the train records `landed` only after `closed_on_base()` finds the `Close` on the base, so this needs a person to rewind the base by hand after the landing. The spec says a landed change can't pass `_close_guards()`, so the bypass is on purpose. A direct or pull-request finish resumes from the change's `PROPOSALS` entry and doesn't merge again. Only a local landing on a rewound base would merge again. That is a real gap but a narrow one.
By: code

## F2. [important] [correctness] The train names `finish` for any member recorded `landed` whose worktree still stands, but it never checks that the base actually holds that member's `Close` commit.

plugins/factory/scripts/train.py:1252: The train names `finish` for any member recorded `landed` whose worktree still stands, but it never checks that the base actually holds that member's `Close` commit. `status` does check this: `train_of()` sets `unfinished` only when `close_on_trunk()` finds the commit. So the loop and `status` can disagree about the same change, and the loop would rerun close on a change that is not landed. Fix: in `_unfinished()`, also require `sdlc`'s `close_on_trunk()` (or the factory's `closed_on_base()`) to find the commit, as `train_of()` does. Failure scenario: A member is recorded `landed` (`mine["landed"]` set from the base tip) and its worktree stands, but the local base was later reset or rewound so no `Close <name>` is on its first-parent line. `train` names `finish` for it and `train --run` runs `land NNN --close`. Meanwhile `status --json` shows the member without `unfinished`, and its `command` points at another change.

Evidence: plugins/factory/scripts/train.py:1252
Class: code review, round 1
Disposition: wrong
Reason: this is C1's fault seen from the train reading: `landed` is believed without the base being read again. It too can only happen after the base is rewound by hand once the change has landed.
By: code

## F3. [important] [correctness] On a rerun after the merge but before the `Close` commit exists, `close_on_trunk()` returns "".

scripts/closing.py:1594: On a rerun after the merge but before the `Close` commit exists, `close_on_trunk()` returns "". `unknown_fixes()` then takes its ids from `c.entry`'s kept `fixes_unknown`, which may be a stale `PROPOSALS` entry from an earlier proposal. `fix_trailers()` in `_step_remove_folder` writes `report["fixes_unknown"]` only when something is missing, so the stale ids survive into the report and the train's exit. Fix: when there is no `Close` commit yet, skip `unknown_fixes()` here and let `_step_remove_folder`'s `fix_trailers()` set the report, or clear the key before it runs. Failure scenario: A change is proposed through a pull request, its entry keeps `fixes_unknown: {ids: [2026-..-1]}`, and it is then landed locally (land switched from pr). The merge succeeds and the close stops before `remove folder`. On the rerun, `unknown_fixes` reports the stale id as unknown, even though GitHub now holds the entry and the `Close` commit records a real `reported=` date.

Evidence: scripts/closing.py:1594
Class: code review, round 1
Disposition: wrong
Reason: the code does fall back to `kept` when there is no commit. But a stale entry needs a change that was proposed through a pull request and then landed locally, and the kept ids are close's own reading from the proposal. The worst case is a note naming a bug as unknown when it isn't, which stops nothing.
By: code

## F4. [important] [correctness] the new helper `_landed_unfinished` and the three tests after it were put under the existing `# a fix a train stored before 456 (R21)` heading, between `@needs_uv` and the test it marked.

tests/test_train.py:1393: the new helper `_landed_unfinished` and the three tests after it were put under the existing `# a fix a train stored before 456 (R21)` heading, between `@needs_uv` and the test it marked. So `@needs_uv` now decorates the helper, where a mark does nothing, and `test_a_train_holding_an_unmade_fix_stops_and_carries_it` has lost its skip-without-uv guard (compare `git show HEAD:tests/test_train.py`, lines 1391–1393). The fix: put `@needs_uv` back directly above that test's `@pytest.mark.parametrize("how", ...)`, take it off `_landed_unfinished`, and move the 792 helper and tests out of the 456 section, under a heading of their own. They run `sdlc.py close` through the landing, so mark each new test that does with `@needs_uv` as its neighbours are.

Evidence: tests/test_train.py:1393
Class: code review, round 1
Disposition: wrong
Reason: the misplacement is real (HEAD has `@needs_uv` right above that test's `parametrize`). The suite itself runs under `uv run`, so that guard almost never matters. C5 carries the fix.
By: code

## F5. [nit] [correctness] `intent.write_text(intent.read_text().replace(...))` gives no `encoding="utf-8"` or `newline="\n"`, unlike the rest of the new tests

tests/test_register_github.py:1756: `intent.write_text(intent.read_text().replace(...))` gives no `encoding="utf-8"` or `newline="\n"`, unlike the rest of the new tests

Evidence: tests/test_register_github.py:1756
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [correctness] the new `landed` branch repeats `factory.worktrees(root)[0][0] if factory.worktrees(root) else root`, which reads the worktrees twice, a line that already appears further down the same function.

plugins/factory/scripts/landing.py:4155: the new `landed` branch repeats `factory.worktrees(root)[0][0] if factory.worktrees(root) else root`, which reads the worktrees twice, a line that already appears further down the same function. Working out `main` once at the top would cover both

Evidence: plugins/factory/scripts/landing.py:4155
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [correctness] `train_of()` now calls `load_config(home)` on every call to get the base branch, though `status` already holds `cfg`.

scripts/sdlc.py:6307: `train_of()` now calls `load_config(home)` on every call to get the base branch, though `status` already holds `cfg`. A `trunk` parameter would save the second read

Evidence: scripts/sdlc.py:6307
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F8. [nit] [correctness] `_labels_held` compares against `_wanted(change) - {ARCHIVE_LABEL}`, a step R9's wording leaves out.

scripts/trackers/github.py:1548: `_labels_held` compares against `_wanted(change) - {ARCHIVE_LABEL}`, a step R9's wording leaves out. It is right, because `_managed()` never holds `sdlc`, but the docstring doesn't say why it subtracts. I'm also unsure what happens when a change's `impact` value isn't in `vocabulary`: then `_wanted` would hold a label `_managed` never matches, and every rerun would take the edit path. A test of an impact value outside the vocabulary would settle it

Evidence: scripts/trackers/github.py:1548
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F9. [important] [correctness] The `@needs_uv` that guarded `test_a_train_holding_an_unmade_fix_stops_and_carries_it` (the 456 R21 test) now sits above the new helper `_landed_unfinished`, because the new code was inserted between the decorator and its test.

tests/test_train.py:1392: The `@needs_uv` that guarded `test_a_train_holding_an_unmade_fix_stops_and_carries_it` (the 456 R21 test) now sits above the new helper `_landed_unfinished`, because the new code was inserted between the decorator and its test. The 456 test lost its skip guard, and the decorator now marks a function that isn't a test. Move `@needs_uv` back directly above the 456 test's `@pytest.mark.parametrize`. Also add it to the new tests that run `uv` through `drive_train`, `cmd_land_close` or `_begin` (`test_a_landed_change_with_its_worktree_standing_is_finished_first`, `test_a_finish_asked_for_another_deploy_stops_before_close`, `test_stop_leaves_a_landed_unfinished_change_and_names_it`), as their neighbours have it.

Evidence: tests/test_train.py:1392
Class: test review, round 1
Disposition: fixed
By: test

## F10. [nit] [context] the status paragraph is long, and the `ready` JSON key description sits mid-sentence {docs S low}.

docs/REFERENCE.md:1856: the status paragraph is long, and the `ready` JSON key description sits mid-sentence {docs S low}.

Evidence: docs/REFERENCE.md:1856
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F11. [nit] [context] the status paragraph is long, and the `ready` JSON key description sits mid-sentence

docs/REFERENCE.md:1856: the status paragraph is long, and the `ready` JSON key description sits mid-sentence

Evidence: docs/REFERENCE.md:1856
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F12. [nit] [context] the `status` ready-to-close paragraph is now very long, and the `ready` JSON key description sits mid-sentence

docs/REFERENCE.md:1894: the `status` ready-to-close paragraph is now very long, and the `ready` JSON key description sits mid-sentence

Evidence: docs/REFERENCE.md:1894
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
