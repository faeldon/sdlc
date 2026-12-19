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

## F1. [nit] [correctness] D1 widens R2 by counting vouched `answered` records as built, besides the directed records the spec names.

`.sdlc/work/456-answers-built-before-landing/decisions.md`: D1 widens R2 by counting vouched `answered` records as built, besides the directed records the spec names. It is recorded as an open default, and I judge it reasonable. The person should tick it before landing.

Evidence: .sdlc/work/456-answers-built-before-landing/decisions.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the docstring says only a `done` patch round's report builds an answer, as R15 says, but the spec's R1 and Design text say "any patch report".

`plugins/factory/scripts/factory.py:4176`: the docstring says only a `done` patch round's report builds an answer, as R15 says, but the spec's R1 and Design text say "any patch report". The builder's D3 finding already notes this. A spec wording fix would remove the contradiction.

Evidence: plugins/factory/scripts/factory.py:4176
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `read_patch_ask()` accepts any number of `BASE-TREE:` lines and keeps the last; accept exactly one

plugins/factory/scripts/factory.py: `read_patch_ask()` accepts any number of `BASE-TREE:` lines and keeps the last; accept exactly one

Evidence: plugins/factory/scripts/factory.py
Class: security review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: security

## F4. [nit] [contract] `_amend_patch()` and `_amend_record()` stage paths without `--literal-pathspecs`

plugins/factory/scripts/landing.py: `_amend_patch()` and `_amend_record()` stage paths without `--literal-pathspecs`

Evidence: plugins/factory/scripts/landing.py
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F5. [nit] [contract] `patch_asks(root, folder)[k]` in `_gate_step`, `patch_verdicts` and `_patch_task` can raise `KeyError` on a vouched but unreadable ask record

plugins/factory/scripts/factory.py: `patch_asks(root, folder)[k]` in `_gate_step`, `patch_verdicts` and `_patch_task` can raise `KeyError` on a vouched but unreadable ask record

Evidence: plugins/factory/scripts/factory.py
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F6. [important] [correctness] R7 names `test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`, and it doesn't exist.

tests/test_land.py: R7 names `test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`, and it doesn't exist. No test in `test_land.py` or `test_patch_round.py` reaches the first and fourth bullets of `unbuilt_signals()` in `landing.py`.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [nit] [correctness] the R20 check greps for names and doesn't run the `--fix` refusal the spec asked for.

.sdlc/work/456-answers-built-before-landing/checks.md:26: the R20 check greps for names and doesn't run the `--fix` refusal the spec asked for. Run it once the read-only list allows it, or say in the section why it greps

Evidence: .sdlc/work/456-answers-built-before-landing/checks.md:26
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [correctness] the multi-word `grep -q` phrases in `SKILL.md`, the README and REFERENCE.md break on a rewrap.

.sdlc/work/456-answers-built-before-landing/checks.md:42: the multi-word `grep -q` phrases in `SKILL.md`, the README and REFERENCE.md break on a rewrap. Grep a short token instead

Evidence: .sdlc/work/456-answers-built-before-landing/checks.md:42
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [context] the new "The landing never edits code…" sentence runs past the surrounding wrap width.

docs/REFERENCE.md:1128-1130: the new "The landing never edits code…" sentence runs past the surrounding wrap width. Rewrap it.

Evidence: docs/REFERENCE.md:1128-1130
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F10. [nit] [context] "a factory agent or a landing from before the patch round fixed" is now a long line, and the mid-paragraph rewrap is ragged.

docs/REFERENCE.md:2465-2467: "a factory agent or a landing from before the patch round fixed" is now a long line, and the mid-paragraph rewrap is ragged.

Evidence: docs/REFERENCE.md:2465-2467
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F11. [nit] [context] the "The landing never edits code…" sentence is still wrapped past the surrounding width.

docs/REFERENCE.md:1128-1131: the "The landing never edits code…" sentence is still wrapped past the surrounding width. The line that ends "…under a run lock in the git common dir" runs long. Rewrap it.

Evidence: docs/REFERENCE.md:1128-1131
Class: docs review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F12. [nit] [context] "factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git.

docs/REFERENCE.md:2465: "factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git. Exploration" is still a long, ragged line. Rewrap it.

Evidence: docs/REFERENCE.md:2465
Class: docs review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F13. [nit] [context] the line ending "…behind the person's yes, its decision standing, and lands after.

docs/REFERENCE.md:1131: the line ending "…behind the person's yes, its decision standing, and lands after. One loop runs at a time, under a run lock in the git common dir" is 128 characters, well past the surrounding wrap. Rewrap it.

Evidence: docs/REFERENCE.md:1131
Class: docs review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F14. [nit] [context] "factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git.

docs/REFERENCE.md:2465: "factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git. Exploration" is a 127-character line that ends mid-sentence. Rewrap it.

Evidence: docs/REFERENCE.md:2465
Class: docs review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F15. [nit] [context] the line ending "…and lands after.

docs/REFERENCE.md:1141-1145: the line ending "…and lands after. One loop runs at a time, under a run lock in the git common dir" runs well past the surrounding wrap. Rewrap it.

Evidence: docs/REFERENCE.md:1141-1145
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F16. [nit] [context] "factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git.

docs/REFERENCE.md:2489: "factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git. Exploration" is an overlong line. Rewrap it.

Evidence: docs/REFERENCE.md:2489
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F17. [nit] [context] "only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same" is overlong.

plugins/factory/README.md:189: "only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same" is overlong. Rewrap it.

Evidence: plugins/factory/README.md:189
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
