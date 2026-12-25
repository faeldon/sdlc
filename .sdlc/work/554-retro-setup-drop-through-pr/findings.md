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

Skill evals: ran, 2 of 2; run: .sdlc/reports/cases-2026-12-25-2
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `drop_clause()` builds the issue number with `int(branch.split('-')[0])`, and `_cleanup_plan` gets the string.

`scripts/closing.py:3580`: `drop_clause()` builds the issue number with `int(branch.split('-')[0])`, and `_cleanup_plan` gets the string. Using `sdlc`'s `names_change()` or the existing `_number(c)` would match the neighbours.

Evidence: scripts/closing.py:3580
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F2. [important] [contract] `retrospectives()` now reads every commit on the base branch's first-parent line with the format `…%x00%s%x00%(trailers:key=Sdlc-Counted,valueonly,separator=%x20)`, splits the output on newlines, and unpacks exactly five fields at line 11287.

scripts/sdlc.py:11281: `retrospectives()` now reads every commit on the base branch's first-parent line with the format `…%x00%s%x00%(trailers:key=Sdlc-Counted,valueonly,separator=%x20)`, splits the output on newlines, and unpacks exactly five fields at line 11287. Git doesn't unfold a trailer value that continues onto the next line, so the continuation comes out as a row of its own. I reproduced this in a scratch repo: one commit whose message ends in `Sdlc-Counted: abc` followed by an indented `def` line, then a `Retrospective` commit, and `retrospectives()` raises `ValueError: not enough values to unpack (expected 5, got 1)`. The commit doesn't need to be a retrospective. Any commit that reaches the base branch's line can do it, such as a contributor's commit rebase-merged through a pull request whose message nobody reads closely. From then on `retro_due()` raises, so `status` (sdlc.py:15962), the release paths (sdlc.py:10657, closing.py:4284), `retro` and `retro-commit` fail in every clone. Because a protected base branch's history can't be rewritten, the only way out is a code change. Fix:

Evidence: scripts/sdlc.py:11281
Class: security review, round 1
Disposition: fixed
By: security

## F3. [nit] [contract] scripts/closing.py:5163 `_tree_with()` writes every path as mode `100644`.

scripts/closing.py:5163 `_tree_with()` writes every path as mode `100644`. When `_replayed_register()` renumbers ids in another file, an executable file loses its exec bit and a symlink becomes a plain file holding its target. Keep the mode from `ls-tree`

Evidence: reviews/round-1/security.md
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F4. [nit] [correctness] checks.md `## pr-check`: the final `grep -qiE 'retro|setup|drop'` runs over the whole JSON, so a future unrelated prerequisite wording containing "setup" would fail it; match the three commands' own phrases instead

checks.md `## pr-check`: the final `grep -qiE 'retro|setup|drop'` runs over the whole JSON, so a future unrelated prerequisite wording containing "setup" would fail it; match the three commands' own phrases instead

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F5. [important] [context] The *Retrospectives* paragraph says `retro()` is "bounded by the newest `Retrospective YYYY-MM-DD` commit, which only `cmd_retro_commit` writes".

AGENTS.md:237: The *Retrospectives* paragraph says `retro()` is "bounded by the newest `Retrospective YYYY-MM-DD` commit, which only `cmd_retro_commit` writes". With `land = "pr"`, the window now starts at the commit named by `Sdlc-Counted: <sha>`. A retrospective proposed through a pull request carries that trailer, and the merged commit is no longer the start. The paragraph also never mentions that `retro-commit` proposes through a pull request, though its Setup and Dropping paragraphs now do. Edit: after "which only `cmd_retro_commit` writes", add something like "(or, where `land` is `"pr"`, proposes through `closing._record_pr()`, and the next window starts at its `Sdlc-Counted` commit)". Point to REFERENCE.md, *Landing through a pull request*, *A retrospective's window*.

Evidence: AGENTS.md:237
Class: docs review, round 1
Disposition: fixed
By: docs

## F6. [important] [context] In *Retrospectives*, "everything since the last `Retrospective YYYY-MM-DD` commit" is now false in pull-request mode.

docs/REFERENCE.md:2193: In *Retrospectives*, "everything since the last `Retrospective YYYY-MM-DD` commit" is now false in pull-request mode. The window starts at `Sdlc-Counted`, so the retrospective doesn't count what landed while its pull request waited. Add a clause or a pointer to *Landing through a pull request* (*A retrospective's window*). The same section's line 2689, "commits those files and nothing else, as the next retrospective's boundary", needs the same pointer.

Evidence: docs/REFERENCE.md:2193
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [nit] [context] the item-5 edit leaves a short, ragged wrapped line ("`[git] land` is `"pr"`, through ...

docs/REFERENCE.md:849-852: the item-5 edit leaves a short, ragged wrapped line ("`[git] land` is `"pr"`, through ... `[git] land`). A refused"). Reflow it.

Evidence: docs/REFERENCE.md:849-852
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F8. [nit] [context] not changed.

docs/CONTRIBUTING.md: not changed. I found no `retro-commit`, `setup-commit` or `Drop` references there, so nothing in it is false.

Evidence: docs/CONTRIBUTING.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F9. [nit] [correctness] `drop_clause()` builds the issue number with `int(branch.split('-')[0])`, and `_cleanup_plan` gets the string.

scripts/closing.py:3582: `drop_clause()` builds the issue number with `int(branch.split('-')[0])`, and `_cleanup_plan` gets the string. Using `sdlc`'s `names_change()` or the existing `_number(c)` would match the neighbours.

Evidence: scripts/closing.py:3582
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F10. [nit] [contract] scripts/closing.py:4733 `ls-files --stage -- path` reads `path` as a pathspec, so a path holding glob characters could match several entries, and `split(" ", 1)[0]` would take the first one's mode.

scripts/closing.py:4733 `ls-files --stage -- path` reads `path` as a pathspec, so a path holding glob characters could match several entries, and `split(" ", 1)[0]` would take the first one's mode. Add `--literal-pathspecs` here, as `_clear_checkout()` does.

Evidence: reviews/round-2/security.md
Class: security review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F11. [nit] [correctness] `.sdlc/work/554-retro-setup-drop-through-pr/checks.md` `## pr-check`: the final `grep -qiE 'retro|setup|drop'` runs over the whole JSON, so a future unrelated prerequisite wording containing "setup" would fail it; match the three commands' own phrases instead

`.sdlc/work/554-retro-setup-drop-through-pr/checks.md` `## pr-check`: the final `grep -qiE 'retro|setup|drop'` runs over the whole JSON, so a future unrelated prerequisite wording containing "setup" would fail it; match the three commands' own phrases instead

Evidence: reviews/round-2/test.md
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [nit] [context] the item-5 edit still leaves a short, ragged line ("`[git] land`).

docs/REFERENCE.md:849-852: the item-5 edit still leaves a short, ragged line ("`[git] land`). A refused"). Reflow it.

Evidence: docs/REFERENCE.md:849-852
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F13. [nit] [context] the *Retrospectives* reflow leaves a short ragged line ("`rate.by_version`'s), open changes and").

docs/REFERENCE.md:2200-2201: the *Retrospectives* reflow leaves a short ragged line ("`rate.by_version`'s), open changes and"). Reflow the rest of that paragraph.

Evidence: docs/REFERENCE.md:2200-2201
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F14. [nit] [context] AGENTS.md:65-71, 297-326: the diff re-wraps the Mechanism-vs-policy, Metrics and Setup paragraphs with no change in meaning, so the diff is noisier than the change.

AGENTS.md:65-71, 297-326: the diff re-wraps the Mechanism-vs-policy, Metrics and Setup paragraphs with no change in meaning, so the diff is noisier than the change. Restore the original wrapping where nothing in the text changed.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
