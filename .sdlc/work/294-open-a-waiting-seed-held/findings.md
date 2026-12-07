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

Skill evals: ran, 2 of 2; run: .sdlc/reports/cases-2026-12-07-3

## F1. [important] [correctness] the new Step 0 stops on any id that `next_up.seeds` doesn't hold and calls it "no entry has that id".

skills/intent/SKILL.md:61: the new Step 0 stops on any id that `next_up.seeds` doesn't hold and calls it "no entry has that id". `seeds` holds only ideas and bugs, so a nit's id, alone or in a group with ideas, now stops the run with a false reason. The factory also sends such groups here (`SEED_INTENT` passes every id). Say that `seeds` covers ideas and bugs only. An id the register holds as a `[nit]` has no standing and is taken as before. Stop with "no entry" only when the register has no such id. Add those key words to `test_build_and_intent_write_the_after_wait`.

Evidence: skills/intent/SKILL.md:61
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `taker` picks the first change naming the seed (`holder`), then discards it if that one is dropped.

scripts/sdlc.py:8071: `taker` picks the first change naming the seed (`holder`), then discards it if that one is dropped. With a dropped change awaiting close and a later live change naming the same seed, `taker` is None. Dependents then stay `waiting` and are told "no change has taken it", with no `depends_on`, which breaks R2. Pick the first live match instead, for example `next((c for ref, c in named if c in live and ref_matches(ref, e)), None)` per idea, as the spec's design says. Add that two-change case to `test_an_after_seed_held_only_by_a_dropped_change_still_waits`.

Evidence: scripts/sdlc.py:8071
Class: code review, round 1
Disposition: fixed
By: code

## F3. [important] [correctness] a `hold_only` question offers `edit the intent`, but the instruction still says that for a Tier 2 it must "also send the spec-writer the change, as a revision".

plugins/factory/skills/build/SKILL.md:344: a `hold_only` question offers `edit the intent`, but the instruction still says that for a Tier 2 it must "also send the spec-writer the change, as a revision". There is no spec draft to revise. Following it spends a spec-writer run that R9/R11 skip, and turns the hold-only ask into the ordinary one. Limit that clause to a Tier 2 with a spec draft; with `hold_only`, rewrite the intent and run S4 again. Line 341 also needs the `hold_only` case: it says to show the spec draft and that "the only spend so far is the spec-writer's run", and neither is true there.

Evidence: plugins/factory/skills/build/SKILL.md:344
Class: code review, round 1
Disposition: fixed
By: code

## F4. [nit] [correctness] `if spec else None` records `spec: null` for an empty spec draft file while `hold_only` is false, so `open-seed` then says the draft changed.

plugins/factory/scripts/factory.py:8581: `if spec else None` records `spec: null` for an empty spec draft file while `hold_only` is false, so `open-seed` then says the draft changed. Use `if spec is not None`

Evidence: plugins/factory/scripts/factory.py:8581
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [correctness] R5's "union over the group, unique and ascending" has no test that would fail without it.

tests/test_factory_seed.py: R5's "union over the group, unique and ascending" has no test that would fail without it. `test_seed_gives_the_after_seeds_changes_as_depends_on` only ever expects `[]` or `["009"]`, from at most one entry with a wait, so `group_depends()` could return duplicates in any order and still pass. Add a case where two group members' `depends_on` overlap and differ, for example `factory.group_depends(["a", "b"], {"a": {"depends_on": ["1000", "009"]}, "b": {"depends_on": ["999", "009"]}}) == ["009", "999", "1000"]`.

Evidence: tests/test_factory_seed.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [nit] [correctness] R1 says `depends_on` is unique, but no case has two `After:` seeds taken by the same change, so a list in place of the set in `_standings()` would pass.

tests/test_next_up.py:872: R1 says `depends_on` is unique, but no case has two `After:` seeds taken by the same change, so a list in place of the set in `_standings()` would pass. Add one and assert the number appears once

Evidence: tests/test_next_up.py:872
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F7. [nit] [correctness] the "only an `edits` wait" case asserts only the `--task spec` refusal, which a case with no wait at all also gives.

tests/test_factory_seed.py:1500: the "only an `edits` wait" case asserts only the `--task spec` refusal, which a case with no wait at all also gives. Assert that `factory.waits_on()` reports an `edits` wait for that draft, so the case can't pass without one

Evidence: tests/test_factory_seed.py:1500
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F8. [nit] [correctness] R11's check on the intent skill doesn't assert that a `waiting` or `building` seed stops the run, so that sentence could be dropped and the test would pass.

tests/test_factory_seed.py:1568: R11's check on the intent skill doesn't assert that a `waiting` or `building` seed stops the run, so that sentence could be dropped and the test would pass. Assert a short token such as `the run stops`

Evidence: tests/test_factory_seed.py:1568
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [correctness] `missing_waits()` says it matches by value (`9` and `009` are one number), and no test writes `depends_on: [9]`

tests/test_factory_seed.py:1454: `missing_waits()` says it matches by value (`9` and `009` are one number), and no test writes `depends_on: [9]`

Evidence: tests/test_factory_seed.py:1454
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [nit] [correctness] R9 says the hold-only preview carries the draft intent, but the test asserts only its first line and that `## Requirements` is absent.

tests/test_factory_seed.py:1481: R9 says the hold-only preview carries the draft intent, but the test asserts only its first line and that `## Requirements` is absent. Assert a line from the draft's Problem

Evidence: tests/test_factory_seed.py:1481
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [important] [context] the new paragraph says every Tier 2 seed whose `After:` seeds are taken "skips the spec-writer", and that its question "offers the hold alone".

plugins/factory/README.md:57: the new paragraph says every Tier 2 seed whose `After:` seeds are taken "skips the spec-writer", and that its question "offers the hold alone". That is false when the group holds a nit. The spec-writer then runs as usual (build `SKILL.md`: "A nit needs the spec's `Nits taken in:` line"), `start` refuses a Tier 2 with no spec draft, and the question is the ordinary one with the hold put first. Edit: "…and a Tier 2 whose group holds no nit skips the spec-writer. Its question then offers the hold alone, …".

Evidence: plugins/factory/README.md:57
Class: docs review, round 1
Disposition: fixed
By: docs

## F12. [nit] [context] a hold-only Tier 2 waiting on your yes shows on the board as "a Tier 2 has no spec draft yet", not "waits for your yes", because `seed_draft()` needs `runs/spec-draft.md` for `waits`.

docs/REFERENCE.md:864: a hold-only Tier 2 waiting on your yes shows on the board as "a Tier 2 has no spec draft yet", not "waits for your yes", because `seed_draft()` needs `runs/spec-draft.md` for `waits`. The sentence could say so; whether the card should instead read as waiting is a code question this pass doesn't settle.

Evidence: docs/REFERENCE.md:864
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
