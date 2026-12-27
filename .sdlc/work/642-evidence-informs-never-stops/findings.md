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

## F1. [nit] [correctness] the reflowed line is longer than its neighbours

plugins/factory/skills/build/SKILL.md:455: the reflowed line is longer than its neighbours

Evidence: plugins/factory/skills/build/SKILL.md:455
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the R1 test asserts that `build/round-1.md` has no problem line, but it doesn't check that `runs/mend-causes` is untouched.

tests/test_evidence_record.py:803: the R1 test asserts that `build/round-1.md` has no problem line, but it doesn't check that `runs/mend-causes` is untouched. This is covered elsewhere.

Evidence: tests/test_evidence_record.py:803
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] `plugins/factory/README.md`:~1422: the `runs/never-ran.jsonl` entry names "642" bare.

`plugins/factory/README.md`:~1422: the `runs/never-ran.jsonl` entry names "642" bare. That fits how the README refers to other changes, so I'm only flagging it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [important] [correctness] .sdlc/work/642-evidence-informs-never-stops/checks.md (section *The citation judge is gone*, first line): the pattern includes `CITED_[A-Z_]+` and searches `scripts/`.

.sdlc/work/642-evidence-informs-never-stops/checks.md (section *The citation judge is gone*, first line): the pattern includes `CITED_[A-Z_]+` and searches `scripts/`. `scripts/sdlc.py:13118-13154` defines `CITED_EXTS`, `CITED_TOKEN_RE`, `CITED_NAME_RE` and `CITED_LINE_RE`, which belong to the context-doc citation reader and have nothing to do with the evidence judge. Under a regex engine that supports `\b` (GNU, `-P`), `git grep` matches them, so the `!` fails and the check exits 1. On this macOS `git grep -E`, `\b` after the group matches nothing, so the check passes without testing anything. Either way it can't be trusted. Narrow it to `plugins/factory/scripts` plus the names that are really the judge's, and drop the `\b`.

Evidence: reviews/land-1/behaviour.md
Class: behaviour review, landing round 1
Disposition: recorded
By: behaviour
