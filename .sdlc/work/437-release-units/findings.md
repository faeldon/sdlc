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

## F1. [nit] [correctness] Loosening `test_release_publish_and_measuring_never_read_the_register` from a substring to `\b(nits|inbox)` is needed because "units" contains "nits".

tests/test_nits.py:212: Loosening `test_release_publish_and_measuring_never_read_the_register` from a substring to `\b(nits|inbox)` is needed because "units" contains "nits". It still catches `nits`, `nit_` and `inbox` at a word start, but a word that merely contains them no longer fails. Anchor only `nits`, and keep the other words as plain substrings.

Evidence: tests/test_nits.py:212
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F2. [nit] [correctness] `print_status` builds the list of changes touching a unit with `c not in untouched`, which compares whole dicts and is quadratic.

scripts/sdlc.py:13453: `print_status` builds the list of changes touching a unit with `c not in untouched`, which compares whole dicts and is quadratic. Split `rel["changes"]` once, by the `units` key.

Evidence: scripts/sdlc.py:13453
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [correctness] After `release one unit alone`, Step 2 asks the question again.

skills/release/SKILL.md:114: After `release one unit alone`, Step 2 asks the question again. The skill doesn't say that question's answers drop the `release one unit alone` option. Say so.

Evidence: skills/release/SKILL.md:114
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [important] [correctness] R11's first sentence has no test.

tests/test_release_units.py: R11's first sentence has no test. With `git.push` naming `release`, `release` should push the base branch and then each new tag through `closing._push()`, never forced. Neither `test_release_one_unit` nor `test_release_makes_every_unit_in_one_commit` sets `git.push`, and the only push the file exercises is `publish`. Reverting the push loop in `cmd_release` would leave every test green. Add a test against a bare remote with `[git] push = "release"`. It should release two units, then assert the remote holds the base branch commit and both new tags. A second assertion should show that a repo without `release` in `git.push` pushes nothing.

Evidence: tests/test_release_units.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [important] [correctness] R17 asks that every new test needing no shebang fake be marked `portable`.

tests/test_release_units.py: R17 asks that every new test needing no shebang fake be marked `portable`. Only two tests carry the mark (lines 147 and 170). The rest use real git repos and `sdlc` calls in the same way and use no shebang fakes. Mark them `portable`, or say in each docstring why it can't be (for example, its `after_bump` is an `echo >>` shell command).

Evidence: tests/test_release_units.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [nit] [correctness] the `BAD` table's `"version_files beside units"` case is special-cased twice inside the test body, which is hard to follow

tests/test_release_units.py:222: the `BAD` table's `"version_files beside units"` case is special-cased twice inside the test body, which is hard to follow

Evidence: tests/test_release_units.py:222
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [correctness] the `"a tag with a placeholder of its own"` case asserts only the prefix `release.unit writer: tag`, which a wrong refusal reason could also satisfy

tests/test_release_units.py:249: the `"a tag with a placeholder of its own"` case asserts only the prefix `release.unit writer: tag`, which a wrong refusal reason could also satisfy

Evidence: tests/test_release_units.py:249
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [important] [context] The new `[[release.unit]]` sample sits before `due_after_changes` and `due_after_days`, in the middle of the `[release]` block.

docs/REFERENCE.md:73-74: The new `[[release.unit]]` sample sits before `due_after_changes` and `due_after_days`, in the middle of the `[release]` block. In TOML those two keys now read as part of the last unit, which is false. `release.due_after_changes` is a `[release]` key (see line 1417). Move the `[[release.unit]]` block after `due_after_days`, so that it ends the `[release]` sample, just before `[retro]`.

Evidence: docs/REFERENCE.md:73-74
Class: docs review, round 1
Disposition: fixed
By: docs

## F9. [nit] [context] docs/REFERENCE.md:1541-1543 {docs S low}: The shim paragraph's new text runs into "A path kept for good…" on the same line.

docs/REFERENCE.md:1541-1543 {docs S low}: The shim paragraph's new text runs into "A path kept for good…" on the same line. Start that sentence on a new line, or start a new paragraph.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F10. [nit] [correctness] The loosening still anchors `inbox` and `nit_` at a word start along with `nits`; only `nits` needs it, so keep the other words as plain substrings

tests/test_nits.py:212: The loosening still anchors `inbox` and `nit_` at a word start along with `nits`; only `nits` needs it, so keep the other words as plain substrings

Evidence: tests/test_nits.py:212
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [correctness] `print_status` still builds the list with `c not in untouched`, which compares whole dicts and is quadratic.

scripts/sdlc.py:13457: `print_status` still builds the list with `c not in untouched`, which compares whole dicts and is quadratic. Split `rel["changes"]` once, by the `units` key

Evidence: scripts/sdlc.py:13457
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F12. [nit] [correctness] After `release one unit alone`, the skill doesn't say the repeated question's answers drop that option.

skills/release/SKILL.md:112: After `release one unit alone`, the skill doesn't say the repeated question's answers drop that option. Say so

Evidence: skills/release/SKILL.md:112
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F13. [nit] [context] The shim paragraph's new text runs into "A path kept for good…" on the same line.

docs/REFERENCE.md:1541-1543: The shim paragraph's new text runs into "A path kept for good…" on the same line. Start that sentence on a new line, or start a new paragraph.

Evidence: docs/REFERENCE.md:1541-1543
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
