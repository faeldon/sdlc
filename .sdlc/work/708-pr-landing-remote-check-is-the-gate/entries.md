# 708-pr-landing-remote-check-is-the-gate — entries

Retire 2026-12-30-13: taken in by 708-pr-landing-remote-check-is-the-gate

## [2026-12-30-34] [idea] Write `_pr_red`'s FAIL before moving the change to `live`

Left undone by 708-pr-landing-remote-check-is-the-gate, carried forward when it landed: `landing._pr_red()` writes the member back to `live` (with `reproposes`) before it writes the `Scope: pr` FAIL. A process killed between the two leaves a live change with no red record, and the next run gates its remainder and proposes it again unpatched. Its named checks then go red again and the train puts it back in line, so nothing lands red, but a round is spent. Writing the FAIL first would need the gate record to tolerate a FAIL on a change still marked `proposed`.
See .sdlc/work/708-pr-landing-remote-check-is-the-gate/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-35] [idea] Keep each failing check's own link in a red pull-request attempt

Left undone by 708-pr-landing-remote-check-is-the-gate, carried forward when it landed: GitHub's rollup gives each check run its own `detailsUrl`, but `check_runs()` keeps only the word, so the red attempt names `<pr url>/checks` for every failing check. Keeping the URL would let the patch round's builder open the failing job's log directly.
See .sdlc/work/708-pr-landing-remote-check-is-the-gate/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-36] [nit] Add `unknown` to the merged-past parametrization

Left undone by 708-pr-landing-remote-check-is-the-gate, filed as a nit when it landed: R7's `unknown` word on a merged pull request (head not the commit close pushed) is covered by `pr_gate()`'s pure test alone; the train's merged-past test covers `FAILURE` and `missing`.
See .sdlc/work/708-pr-landing-remote-check-is-the-gate/notes.md in its commit.

Theme: tests
Paths: tests/test_land_pr.py
Cost: S
Value: low
Raised by: 708-pr-landing-remote-check-is-the-gate

## [2026-12-30-37] [nit] the `pr_checks` section should tell a host to pin each required check's source in the ruleset and to list `.github/workflows/` as `[review] sensitive`, since the PR's own workflow runs the gate

Raised by the security review of 708-pr-landing-remote-check-is-the-gate, round 1: docs/REFERENCE.md:576: the `pr_checks` section should tell a host to pin each required check's source in the ruleset and to list `.github/workflows/` as `[review] sensitive`, since the PR's own workflow runs the gate

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: med
Raised by: 708-pr-landing-remote-check-is-the-gate (contract)

## [2026-12-30-38] [nit] R8 says the FAIL attempt names each failing check's conclusion and link.

Raised by the test review of 708-pr-landing-remote-check-is-the-gate, round 1: `.sdlc/work/708-pr-landing-remote-check-is-the-gate/build/round-1.md`: R8 says the FAIL attempt names each failing check's conclusion and link. The builder wrote `lint: failing, <pr url>/checks`, and its own decision line flags that as a default. The test asserts only `"lint: failing, "`, so a missing link wouldn't be caught. Assert the URL, or have the arbiter confirm the spec's wording.

Theme: tests
Paths: .sdlc/work/708-pr-landing-remote-check-is-the-gate/build/round-1.md
Cost: S
Value: med
Raised by: 708-pr-landing-remote-check-is-the-gate (correctness)
