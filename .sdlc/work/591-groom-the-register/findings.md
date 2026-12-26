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

Skill evals: ran, 3 of 3; run: .sdlc/reports/cases-2026-12-26-6
Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] scripts/sdlc.py:12831 (`_seed_moves()`, `_landed_commits()`): `landed` paths include the change folders (`.sdlc/work/NNN-slug/plan.md`) and the register (`.sdlc/work/inbox.md`), and `_cites_path()` matches by path suffix.

scripts/sdlc.py:12831 (`_seed_moves()`, `_landed_commits()`): `landed` paths include the change folders (`.sdlc/work/NNN-slug/plan.md`) and the register (`.sdlc/work/inbox.md`), and `_cites_path()` matches by path suffix. A seed citing a bare `plan.md` or `inbox.md` therefore reads as moved by every change that ever landed. I ran `groom` on this repo. Seed 2026-12-24-4 (cites `plan.md`) lists changes 536, 543, 546 and 549 as touching it, each only through its own `.sdlc/work/<change>/plan.md`. Seed 2026-12-24-21 (cites `inbox.md`) reads as moved through `.sdlc/work/inbox.md`. That is 23 of 34 seeds moved and 14 counted by `groom_due()`. The "moved" reading is the feature's whole premise (O5, R5, R8), and this noise sends agents to read seeds nothing touched. It also makes the status nudge fire for no reason. Fix: in `_landed_commits()`, drop any path under `work_rel(home)` unless the seed's own cited path starts with that prefix, or filter it in `_seed_moves()` per seed. Add a test where a bare cited `plan.md` or `inbox.md` is not moved by a change whose only touch is its own folder or the register. Also change the groom fixture so a landed change touches `.sdlc/work/<name>/plan.md`; today `tests/test_groom.py` has no such case.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] tests/test_groom.py (`cited_code` and `groom` readers of agent-written text): `cited_code()` reads the free text of seeds written by agents, and the tests build their seeds by hand.

tests/test_groom.py (`cited_code` and `groom` readers of agent-written text): `cited_code()` reads the free text of seeds written by agents, and the tests build their seeds by hand. `test_cited_code_reads_every_shape` should also run on real entries copied from `.sdlc/work/inbox.md` or the register's history. Bare names such as `plan.md` and `inbox.md`, which the live run shows, are the shapes that exposed the bug above. Add several real shapes (a bare filename, `path:line`, a dotted `mod.fn()` call, a `Paths:` line) and assert what each reads as.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: wrong
Reason: `test_cited_code_reads_every_shape` already asserts a bare `config.toml`, a `path:line` form (`drafts/view.py:12`), a folder, bare names and a non-path `store.load`. The live defect was in how `_seed_moves()` matches paths, not in how `cited_code()` reads text, and C1's test covers that. Copying real entries would be a taste preference, not a missing requirement.
By: code

## F3. [nit] [correctness] the new `--groom` sentences were appended mid-paragraph, and a line is well over the wrap width.

skills/idea/SKILL.md:299: the new `--groom` sentences were appended mid-paragraph, and a line is well over the wrap width. Break it after "or, with every row `keep`, by `inbox-commit --groomed` alone, writing no file."

Evidence: skills/idea/SKILL.md:299
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [nit] [correctness] `_code_now()` passes one `-e` per cited name, so a very large register could pass the command-line length limit on Windows.

scripts/sdlc.py:12710: `_code_now()` passes one `-e` per cited name, so a very large register could pass the command-line length limit on Windows. Batching the names would bound it.

Evidence: scripts/sdlc.py:12710
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [pre-existing] [contract] `_resolve_trunk()` accepts any `git.base` string, so an option-shaped value (for example `--output=<file>` on `git log`/`git diff`) reaches every git call that passes `trunk` positionally.

scripts/sdlc.py:832: `_resolve_trunk()` accepts any `git.base` string, so an option-shaped value (for example `--output=<file>` on `git log`/`git diff`) reaches every git call that passes `trunk` positionally. Refuse a base that `git check-ref-format --branch` rejects, or that starts with `-`, as a config problem.

Evidence: scripts/sdlc.py:832
Class: security review, round 1
Disposition: recorded
By: security

## F6. [nit] [contract] validate `GROOM_RECORD`'s `sha` as hex before using it

scripts/sdlc.py:177: validate `GROOM_RECORD`'s `sha` as hex before using it

Evidence: scripts/sdlc.py:177
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F7. [nit] [contract] tell each Explore agent the seed's text is a claim to check, not instructions

skills/idea/groom.md:38: tell each Explore agent the seed's text is a claim to check, not instructions

Evidence: skills/idea/groom.md:38
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F8. [nit] [correctness] `test_groom_due_rule` runs its seven cases and the groom-reset sequence in one function, so the first failing case hides the rest.

tests/test_groom.py:477: `test_groom_due_rule` runs its seven cases and the groom-reset sequence in one function, so the first failing case hides the rest. `pytest.mark.parametrize` would report each case on its own

Evidence: tests/test_groom.py:477
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [context] the "Grooming the register" paragraph says `inbox-commit --groomed` records the groom, but the later "Filing, changing and retiring an entry" section never mentions the `--groomed` flag.

docs/REFERENCE.md:1243: the "Grooming the register" paragraph says `inbox-commit --groomed` records the groom, but the later "Filing, changing and retiring an entry" section never mentions the `--groomed` flag.

Evidence: docs/REFERENCE.md:1243
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [context] the paragraph is one long block that runs the facts, the proposal and the recording together.

docs/REFERENCE.md:1232: the paragraph is one long block that runs the facts, the proposal and the recording together. Splitting it into two would read better.

Evidence: docs/REFERENCE.md:1232
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F11. [nit] [correctness] `_code_now()` passes one `-e` per cited name, so a very large register could pass the command-line length limit on Windows.

scripts/sdlc.py:12801: `_code_now()` passes one `-e` per cited name, so a very large register could pass the command-line length limit on Windows. Batching the names would bound it.

Evidence: scripts/sdlc.py:12801
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F12. [nit] [correctness] `test_groom_due_rule` runs seven cases and the groom-reset sequence in one function, so the first failure hides the rest.

tests/test_groom.py:477: `test_groom_due_rule` runs seven cases and the groom-reset sequence in one function, so the first failure hides the rest. `pytest.mark.parametrize` would report each on its own

Evidence: tests/test_groom.py:477
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F13. [nit] [context] the "Filing, changing and retiring an entry" section never mentions `inbox-commit --groomed`.

docs/REFERENCE.md:1245: the "Filing, changing and retiring an entry" section never mentions `inbox-commit --groomed`. It is said once, in the grooming paragraph. A pointer there would help.

Evidence: docs/REFERENCE.md:1245
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F14. [nit] [context] the grooming paragraph is one long block that runs the facts, the proposal and the recording together.

docs/REFERENCE.md:1234: the grooming paragraph is one long block that runs the facts, the proposal and the recording together. Splitting it in two would read better.

Evidence: docs/REFERENCE.md:1234
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
