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

## F1. [nit] [correctness] plugins/factory/scripts/factory.py (`cmd_open_seed`, around `opened.write_text`): a crash between `new` succeeding and the `opened` write would let a rerun run `new` twice.

plugins/factory/scripts/factory.py (`cmd_open_seed`, around `opened.write_text`): a crash between `new` succeeding and the `opened` write would let a rerun run `new` twice. The window is tiny and R11 only covers a stop after `new`; writing `opened` atomically would narrow it further.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] plugins/factory/scripts/factory.py (`seeded_intent`): a rerun feeds the already-seeded change `intent.md` back in as the scaffold.

plugins/factory/scripts/factory.py (`seeded_intent`): a rerun feeds the already-seeded change `intent.md` back in as the scaffold. That works because only its frontmatter lines are used, but a comment saying so would help the next reader.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [important] [correctness] the Design's edge case "another session takes the seed between `start` and the yes" has no test.

tests/test_factory_seed.py: the Design's edge case "another session takes the seed between `start` and the yes" has no test. `cmd_open_seed` re-reads `next_up` before `new` and refuses with "is no longer an open seed", but nothing would fail if that check were removed. Add a test that runs `_opened()`, then makes an open change take the seed (a worktree whose `intent.md` has `idea: <seed>`, as the `taken` case in `_refusal_case` does). It should then assert that `cmd_open_seed` exits 1, runs no `new` (spy on `_sdlc`), writes no `opened`, and leaves the seed folder in place.

Evidence: tests/test_factory_seed.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [nit] [correctness] the `ignored` case sets up `.gitignore` and the index by hand, so it passes only if `check-ignore` reads the index.

tests/test_factory_seed.py:179: the `ignored` case sets up `.gitignore` and the index by hand, so it passes only if `check-ignore` reads the index. The docstring says so; fine, but a second case with an untracked register would pin the other path

Evidence: tests/test_factory_seed.py:179
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] R10's order assertion (`new`, `sync`, `rm`) spies on `shutil.rmtree`, so it breaks if the implementation switches to another removal call

tests/test_factory_seed.py:645: R10's order assertion (`new`, `sync`, `rm`) spies on `shutil.rmtree`, so it breaks if the implementation switches to another removal call

Evidence: tests/test_factory_seed.py:645
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [important] [context] AGENTS.md:~226 (the factory paragraph, "it runs `sdlc.py`'s own `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing"): the seed path now also runs `sdlc.py`'s own `new` and `sync`, through `seed` and `open-seed`.

AGENTS.md:~226 (the factory paragraph, "it runs `sdlc.py`'s own `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing"): the seed path now also runs `sdlc.py`'s own `new` and `sync`, through `seed` and `open-seed`. The paragraph says only `fresh`, `upgrade`, the landing and autopilot do. `plugins/factory/README.md` was updated to say so, but this sentence was not. Add "and the seed path (`config`, `status --json`, `new`, `sync`)" to that list.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: wrong
Reason: the sentence is about autopilot's own commands, not the factory in general. The seed path is already described under "Writes before a WAIT" in this diff.
By: docs

## F7. [important] [context] docs/FEATURES.md:95 (`/sdlc-factory:build`): it says build "adds a change to the supervisor" and still describes only a change number.

docs/FEATURES.md:95 (`/sdlc-factory:build`): it says build "adds a change to the supervisor" and still describes only a change number. The diff makes build take a register id as well. It then drafts the intent privately, runs the spec-writer for a Tier 2, and asks one question. Add a clause saying it also accepts a seed id and opens the change only after the yes. `tests/test_feature_map.py` only checks names, so it won't catch this.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [nit] [context] plugins/factory/README.md:~797: the sentence about `sdlc.py` now runs far past the wrap width after the edit.

plugins/factory/README.md:~797: the sentence about `sdlc.py` now runs far past the wrap width after the edit. docs

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F9. [nit] [context] the first-change table still describes the factory path as "/sdlc-factory:build" after intent.

README.md:180–194: the first-change table still describes the factory path as "/sdlc-factory:build" after intent. It could mention starting from a seed id. docs

Evidence: README.md:180–194
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F10. [nit] [correctness] a crash between `new` succeeding and the `opened` write would let a rerun run `new` twice.

plugins/factory/scripts/factory.py:8131: a crash between `new` succeeding and the `opened` write would let a rerun run `new` twice. The window is tiny and R11 only covers a stop after `new`; writing `opened` atomically would narrow it further.

Evidence: plugins/factory/scripts/factory.py:8131
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [correctness] a rerun feeds the already-seeded change `intent.md` back in as the scaffold.

plugins/factory/scripts/factory.py:8042: a rerun feeds the already-seeded change `intent.md` back in as the scaffold. That works because only its frontmatter lines are used, but a comment saying so would help the next reader.

Evidence: plugins/factory/scripts/factory.py:8042
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F12. [nit] [context] the sentence about `sdlc.py` still runs to 163 characters, far past the wrap width.

plugins/factory/README.md:798: the sentence about `sdlc.py` still runs to 163 characters, far past the wrap width.

Evidence: plugins/factory/README.md:798
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F13. [nit] [context] the first-change table still describes the factory path as "/sdlc-factory:build" after intent.

README.md:180–194: the first-change table still describes the factory path as "/sdlc-factory:build" after intent. It could mention starting from a seed id.

Evidence: README.md:180–194
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F14. [nit] [correctness] the `ignored` case sets up `.gitignore` and the index by hand, so it passes only if `check-ignore` reads the index.

tests/test_factory_seed.py:179: the `ignored` case sets up `.gitignore` and the index by hand, so it passes only if `check-ignore` reads the index. A second case with an untracked register would cover the other path

Evidence: tests/test_factory_seed.py:179
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F15. [nit] [context] plugins/factory/README.md:~805: the new sentence about `seed`/`open-seed` and the `sdlc-path` sentence run well past the wrapped line width of the paragraph around them.

plugins/factory/README.md:~805: the new sentence about `seed`/`open-seed` and the `sdlc-path` sentence run well past the wrapped line width of the paragraph around them.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
