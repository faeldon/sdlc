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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] `release_state()` calls any current wait missing from `HELD:` "new", including an overlap the yes already showed.

plugins/factory/scripts/factory.py:2287: `release_state()` calls any current wait missing from `HELD:` "new", including an overlap the yes already showed. In a mixed wait (302), `held_question()` puts only the holding change (288) on `hold.on` and tells the person the train absorbs the other overlap (290). Once 288 closes while 290 is still open, `start` offers a typed-only hold on 290, so the release is refused with "a new wait the yes didn't weigh: 290…". That is false, and the approved run never starts on its own. Fix: have the approving `hold` record the overlaps shown at the yes (for example a vouched `SEEN:` line from `waits_on()`), and leave those out of `new`, while a wait that appeared later still blocks (D3). Add a test that holds a mixed wait, closes the holding change only, and expects `starts` true.

Evidence: plugins/factory/scripts/factory.py:2287
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `hold_wait()` reads `intent.md` before it checks `record is None`.

plugins/factory/scripts/factory.py:5604: `hold_wait()` reads `intent.md` before it checks `record is None`. If the held change is dropped and closed while the supervisor waits, its folder and worktree are gone, and `read_text` raises a traceback. R7 says it returns when the record is gone or won't read. The `_start_out()` call after the loop would also run git from the removed directory. Fix: break on `record is None` before reading the intent, treat an `OSError` reading it the same way, and when the folder is gone emit `released: null` (or a refusal) without calling `_start_out()`. Extend `test_hold_wait_returns_when_the_last_wait_closes`, which only unlinks `held.md`, to remove the whole folder during a pause.

Evidence: plugins/factory/scripts/factory.py:5604
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] the `hold <NNN> --wait` instruction names `run_in_background` but no `timeout`.

plugins/factory/skills/build/SKILL.md:491: the `hold <NNN> --wait` instruction names `run_in_background` but no `timeout`. A background command defaults to 600000 ms, so the wait is stopped after 10 minutes, not "nearly two hours"; say to pass `timeout: 7200000`

Evidence: plugins/factory/skills/build/SKILL.md:491
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [nit] [correctness] once a dropped change is also closed, its worktree is gone and `dep_states()` reads `unknown`, so `why` says "names no open or closed change" rather than "was dropped, not landed".

plugins/factory/scripts/factory.py:2280: once a dropped change is also closed, its worktree is gone and `dep_states()` reads `unknown`, so `why` says "names no open or closed change" rather than "was dropped, not landed". It still stops

Evidence: plugins/factory/scripts/factory.py:2280
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [correctness] `HELD:` takes every `depends_on:` id, including a dropped or unknown one that `start` only warned about at the yes.

plugins/factory/scripts/factory.py:5700: `HELD:` takes every `depends_on:` id, including a dropped or unknown one that `start` only warned about at the yes. `release_state()` then refuses that hold for good

Evidence: plugins/factory/scripts/factory.py:5700
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [correctness] with nothing left open, `held_step()` says the run starts "with no question" even when a wait was dropped or the base config changed, where the build will in fact ask.

scripts/sdlc.py:5937: with nothing left open, `held_step()` says the run starts "with no question" even when a wait was dropped or the base config changed, where the build will in fact ask. R9 words it this way

Evidence: scripts/sdlc.py:5937
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F7. [nit] [contract] only OSError/ValueError are caught around `released_by()`, so another exception on an unrelated change's tree turns a finished close into a failed step

plugins/factory/scripts/landing.py:2003: only OSError/ValueError are caught around `released_by()`, so another exception on an unrelated change's tree turns a finished close into a failed step

Evidence: plugins/factory/scripts/landing.py:2003
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F8. [nit] [contract] an approving record's content-hash vouch outlives `--release`, so restoring the pre-release text re-arms it while the change is still at a HOLDS stage; consider refusing a release once a session started after SINCE

plugins/factory/scripts/factory.py:2234: an approving record's content-hash vouch outlives `--release`, so restoring the pre-release text re-arms it while the change is still at a HOLDS stage; consider refusing a release once a session started after SINCE

Evidence: plugins/factory/scripts/factory.py:2234
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F9. [nit] [contract] one line runs far past the file's wrap width

plugins/factory/skills/build/SKILL.md:757: one line runs far past the file's wrap width

Evidence: plugins/factory/skills/build/SKILL.md:757
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F10. [important] [correctness] R12's `test_hold_refuses[autopilot-release]` can't fail.

tests/test_factory.py: R12's `test_hold_refuses[autopilot-release]` can't fail. Its tree has no approving hold, so without the autopilot guard `hold --release` still exits 1 ("approves no run") and writes nothing. Assert the refusal says "never under autopilot" for every `autopilot*` case, or give the release case an approving hold that would otherwise start.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F11. [important] [correctness] R2/R5 don't pin that `_run_fields()` reads the run the question names.

tests/test_factory.py: R2/R5 don't pin that `_run_fields()` reads the run the question names. The unit test hashes a hand-made dict, and every other expected digest is computed with `_run_fields()` itself, so dropping or hardcoding `mode`, `ui`, `models_at`, `max_runs` or `reviewers` there leaves the tests green; only `rounds` is exercised. Add a test on a host with non-default base-branch `factory.toml` values and a `[review] sensitive` list. It should assert `_run_fields(tree, tier)[k] == start_out[k]` for every `RUN_KEYS`, and that `start`'s `hold.run` is accepted by `hold` and differs once `sensitive` changes.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F12. [important] [correctness] R5's sixth condition (`(tier, stage)` still in `HOLDS`, no `restart`, `upgraded` or `reask`) has no test; deleting both checks in `release_state()` passes.

tests/test_factory.py: R5's sixth condition (`(tier, stage)` still in `HOLDS`, no `restart`, `upgraded` or `reask`) has no test; deleting both checks in `release_state()` passes. Add one that takes an approving hold, moves the change to `stage: build`, and asserts `hold --release` refuses and writes nothing. Also call `release_state()` with a `start` carrying `upgraded`, `restart` and `reask`, and assert `starts` is false.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F13. [important] [correctness] R3's "a rerun changes no byte" can pass while the record is rewritten, because `SINCE:` has one-second resolution and both calls can land in the same second.

tests/test_factory.py: R3's "a rerun changes no byte" can pass while the record is rewritten, because `SINCE:` has one-second resolution and both calls can land in the same second. Stand in for `factory._clock` so it has advanced before the rerun.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F14. [important] [correctness] R7's "returns once `(tier, stage)` has left `HOLDS`" has no test, and neither does the `HOLD_WAIT` bound.

tests/test_factory.py: R7's "returns once `(tier, stage)` has left `HOLDS`" has no test, and neither does the `HOLD_WAIT` bound. Add a pause stub that moves the stage to `build` while the wait is still open, and assert one pause and a return. Add a `HOLD_WAIT = 0` case that returns with no pause and `starts` false. Have the stub raise after a few calls, so a broken exit fails instead of looping.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F15. [important] [correctness] R8's only approving hold reported has `starts: True, why: []`, so `released_by()` could hardcode both and pass.

tests/test_land.py: R8's only approving hold reported has `starts: True, why: []`, so `released_by()` could hardcode both and pass. Add an approving hold that doesn't start (a stale run digest, or a dropped second wait) and assert `starts` false with its `why`.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F16. [important] [correctness] R8 says the loop's exit carries the union of `released`, but the stubbed loop runs only one `--close`, so keeping just the last close's list passes.

tests/test_train.py: R8 says the loop's exit carries the union of `released`, but the stubbed loop runs only one `--close`, so keeping just the last close's list passes. Run two closes with different `released` entries and assert both are in the exit JSON.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F17. [important] [correctness] R9's wiring is untested.

tests/test_board.py: R9's wiring is untested. `test_held_step_names_an_approved_run` hands `held_step()` a made-up dict, `test_status_records_only_gain_keys` checks only that the key exists, and nothing covers the `board.py` line. Add a test with an approving `runs/held.md` on disk, and assert that both `status` and the board's card give `held_approves` and the "approved run" next step.

Evidence: tests/test_board.py
Class: test review, round 1
Disposition: fixed
By: test

## F18. [nit] [correctness] no test covers a failing `_vouch()` in `hold --approves` or `--release`, where nothing should be written, `intent.md` included

tests/test_factory.py: no test covers a failing `_vouch()` in `hold --approves` or `--release`, where nothing should be written, `intent.md` included

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F19. [nit] [correctness] R3's vouch-before-write order is untested; `vouched()` passes in either order

tests/test_factory.py: R3's vouch-before-write order is untested; `vouched()` passes in either order

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F20. [nit] [correctness] `--release` or `--wait` combined with `--on`, `--approves` or each other is refused in code but untested

tests/test_factory.py: `--release` or `--wait` combined with `--on`, `--approves` or each other is refused in code but untested

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F21. [nit] [correctness] `released_by()` has no case for a hold that doesn't name the closed change, or for a dropped held change; both should be left out

tests/test_land.py: `released_by()` has no case for a hold that doesn't name the closed change, or for a dropped held change; both should be left out

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F22. [important] [correctness] after `hold.answer` the person is told only `held until <numbers> land, then its run starts`, so they may close the session expecting the build to happen on its own; have the report also say that it starts by itself only while this session stays open, and that otherwise they run `/sdlc-factory:build NNN` once those land, which asks no question

plugins/factory/skills/build/SKILL.md:490: after `hold.answer` the person is told only `held until <numbers> land, then its run starts`, so they may close the session expecting the build to happen on its own; have the report also say that it starts by itself only while this session stays open, and that otherwise they run `/sdlc-factory:build NNN` once those land, which asks no question

Evidence: plugins/factory/skills/build/SKILL.md:490
Class: ux review, round 1
Disposition: fixed
By: ux

## F23. [important] [correctness] when `hold --wait` returns at its two-hour bound with the hold still waiting, "run Step 0 again" reaches line 195 (`released.starts` false: show why, run `fresh`, ask `start`'s question), which contradicts "run `hold <NNN> --wait` again" and can ask the approved question again; say to read the wait's own `released` first and, when it still waits, rerun the wait with no Step 0, `fresh` or question

plugins/factory/skills/build/SKILL.md:499: when `hold --wait` returns at its two-hour bound with the hold still waiting, "run Step 0 again" reaches line 195 (`released.starts` false: show why, run `fresh`, ask `start`'s question), which contradicts "run `hold <NNN> --wait` again" and can ask the approved question again; say to read the wait's own `released` first and, when it still waits, rerun the wait with no Step 0, `fresh` or question

Evidence: plugins/factory/skills/build/SKILL.md:499
Class: ux review, round 1
Disposition: fixed
By: ux

## F24. [nit] [context] "returns once none of those changes is open" leaves out that `hold <NNN> --wait` also returns after `HOLD_WAIT` (about 110 minutes) while the hold still waits, or when the record is gone or the change has moved on.

plugins/factory/README.md:61: "returns once none of those changes is open" leaves out that `hold <NNN> --wait` also returns after `HOLD_WAIT` (about 110 minutes) while the hold still waits, or when the record is gone or the change has moved on. The build skill and `hold_wait()`'s docstring both say so.

Evidence: plugins/factory/README.md:61
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F25. [nit] [context] "the base branch's factory config or gate changed" is not quite what the digest covers.

plugins/factory/README.md:66: "the base branch's factory config or gate changed" is not quite what the digest covers. `run_digest()` hashes only the run's fields from `factory.toml`, plus `[commands] check` and `[review] sensitive`. So a changed `sensitive` list also stops the release, and a change to an unrelated factory key does not.

Evidence: plugins/factory/README.md:66
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F26. [nit] [context] "`starts its approved run, with no question`" is what `status` and the board print once nothing is open.

docs/REFERENCE.md:873: "`starts its approved run, with no question`" is what `status` and the board print once nothing is open. The build still asks if a wait was dropped or the run changed. For a `spec` approval, only the spec-writer starts, though the waiting line says "builds on its approved run". A short qualifier here would save a reader from expecting too much.

Evidence: docs/REFERENCE.md:873
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F27. [nit] [context] the factory paragraph could point to the approving hold as a yes that starts a run later (`release_state()`, `plugins/factory/README.md`).

AGENTS.md:347: the factory paragraph could point to the approving hold as a yes that starts a run later (`release_state()`, `plugins/factory/README.md`). Nothing there is now false, and `notes.md` already records this as left open.

Evidence: AGENTS.md:347
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F28. [nit] [correctness] `SEEN:` is read from `waits_on()` when `hold` runs, not when the question was asked.

plugins/factory/scripts/factory.py:5726: `SEEN:` is read from `waits_on()` when `hold` runs, not when the question was asked. A same-code change that appears while the dialog is open is recorded as seen and never blocks the release, although the question couldn't have named it as the train's to absorb. Record only waits whose `hold` is false

Evidence: plugins/factory/scripts/factory.py:5726
Class: code review, round 2
Disposition: minor
Reason: raised again, reworded, by round 4 of its review, which it is filed from
By: code

## F29. [nit] [correctness] the rework's catch around `released_by()` in `cmd_land_close()` is untested; make it raise and assert the close still succeeds with `released: []` and `released_problem`

tests/test_land.py: the rework's catch around `released_by()` in `cmd_land_close()` is untested; make it raise and assert the close still succeeds with `released: []` and `released_problem`

Evidence: tests/test_land.py
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F30. [nit] [contract] `start` now rewrites `runs/held.md` before the build question (D5), and the "Writes before a WAIT" list doesn't name it.

AGENTS.md:116: `start` now rewrites `runs/held.md` before the build question (D5), and the "Writes before a WAIT" list doesn't name it. Add a sentence saying this write only takes an approval away

Evidence: AGENTS.md:116
Class: code review, round 3
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F31. [important] [context] it says there are "Seven" writes before a WAIT, each a named exception to confirm-before-writing.

AGENTS.md:116: it says there are "Seven" writes before a WAIT, each a named exception to confirm-before-writing. The rework adds another: `start --for build` on an approving hold that doesn't start writes `RELEASED:` into the change's `runs/held.md` before the build question (`cmd_start()`, `spend_hold()`, D5). Change "Seven" to "Eight". Before "Never a stash" (line 130), add: "And the factory's `start --for build` on an approving hold that doesn't start, which adds `RELEASED:` to the change's `runs/held.md`, vouched, before the build question: it only takes the earlier yes away, and never under autopilot (`cmd_start()`, `spend_hold()`)." At line 257, change "outside the seven above" to "outside the eight above".

Evidence: AGENTS.md:116
Class: docs review, round 3
Disposition: fixed
By: docs

## F32. [nit] [context] the text on spending the yes speaks only of "A released hold".

plugins/factory/README.md:67: the text on spending the yes speaks only of "A released hold". Running `/sdlc-factory:build NNN` while the hold is still waiting also spends it, because `released.starts` is false then too. A few words would warn the person that they need to answer the hold again.

Evidence: plugins/factory/README.md:67
Class: docs review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F33. [nit] [context] "returns once none of those changes is open" leaves out that `hold <NNN> --wait` also returns after `HOLD_WAIT` (6600 s) with the hold still waiting, or when the record is gone or the change has moved on.

plugins/factory/README.md:61: "returns once none of those changes is open" leaves out that `hold <NNN> --wait` also returns after `HOLD_WAIT` (6600 s) with the hold still waiting, or when the record is gone or the change has moved on. The build skill and `hold_wait()`'s docstring both say this.

Evidence: plugins/factory/README.md:61
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F34. [nit] [context] "the base branch's factory config or gate changed" is looser than what `run_digest()` covers, which is the run's own fields, the gate and `[review] sensitive`.

plugins/factory/README.md:66: "the base branch's factory config or gate changed" is looser than what `run_digest()` covers, which is the run's own fields, the gate and `[review] sensitive`. A changed `sensitive` list stops the release, and an unrelated factory key does not.

Evidence: plugins/factory/README.md:66
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F35. [nit] [context] the text on spending the yes speaks only of "A released hold".

plugins/factory/README.md:67: the text on spending the yes speaks only of "A released hold". Running `/sdlc-factory:build NNN` while the hold still waits also spends it, so the person would have to answer the hold again.

Evidence: plugins/factory/README.md:67
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F36. [nit] [context] "`starts its approved run, with no question`" is what `status` and the board print, but the build still asks if a wait was dropped or the run changed.

docs/REFERENCE.md:886: "`starts its approved run, with no question`" is what `status` and the board print, but the build still asks if a wait was dropped or the run changed. A `spec` approval starts only the spec-writer.

Evidence: docs/REFERENCE.md:886
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F37. [nit] [context] the factory paragraph could point to the approving hold as a yes that starts a run later (`release_state()`, the factory README).

AGENTS.md:295: the factory paragraph could point to the approving hold as a yes that starts a run later (`release_state()`, the factory README). Nothing there is false now.

Evidence: AGENTS.md:295
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
