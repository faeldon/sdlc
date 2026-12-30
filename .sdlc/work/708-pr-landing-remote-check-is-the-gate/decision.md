DECISION: READY

## Why
All 15 requirements are built, and all five reviewers (code, security, test, docs, behaviour) returned `VERDICT: PASS`. The round's remote gate is green, and `sdlc.py accept 708` passes `checks.md`. The two steps left for a person need a real repository and Actions minutes, so no test could stand in for them. The red path, the merged-past stop, the config keys and the gate kind all have tests that were each shown to fail when the code was broken.

## Open items
- None. Every review passed with no Critical or High finding. The recorded and minor nits (F1–F7) are written in `findings.md`.

## Decisions to confirm
- SETTLED: D1: The spec's R8 asks for each failing check's name, conclusion and a link. The build gives `<name>: failing, <pr url>/checks`, which is the pull request's checks page. That page is the link the spec asks for, and it uses only what `check_runs()` already reads (R6). The record is a note for the patch round's builder and decides nothing about scope, policy or an interface. `notes.md` carries the per-check URL as a follow-up.
- D2 is a behaviour-check `finding` line, not a blocking decision or a default. It needs no ledger line and is no reason to escalate. It records that `config` omits `pr_checks` while it is `[]`, and `test_pr_checks_and_pr_rest_are_config_keys` pins that.

## What the person should see at the landing
- SHOWN: `docs/REFERENCE.md` (the `pr_checks` section) doesn't yet tell a host to pin each required check's source in its ruleset, or to list `.github/workflows/` as `[review] sensitive`. The PR's own workflow runs the gate, so this matters. The security review's F3 is recorded as a nit.
- SHOWN: `tests/test_land_pr.py` asserts only `"lint: failing, "`, not the link. A missing URL in the red attempt would pass that test (F4, recorded).
- SHOWN: `landing._pr_red()` writes `live` before the FAIL record. A kill between the two costs one patch round, and nothing lands red (`notes.md`).
- SHOWN: Under the new mode, a red check on an open pull request makes autopilot's train stop instead of ejecting. That is stricter than today (R10).

## A check only the person runs
- PERSON: One real landing through a pull request on a repo whose ruleset requires the named checks, with `pr_checks` and `pr_rest` set on its base branch. Expect `pr-check` to show `required checks: met`, the question to say each change is gated by its pull request's checks, the tip to show a `Scope: pr_rest` attempt and no `check`, and the change to land `gate=pr`. It spends Actions minutes. The maintainer runs it.
- PERSON: A deliberately red check on a scratch change should put the change back at `live`, open a patch round, and update the same pull request once the round is done. The maintainer runs it.

## For the person at ship
- Look first at `plugins/factory/scripts/landing.py` (`pr_gated()`, `_pr_red()`, `_pr_waiting()`), then `plugins/factory/scripts/train.py` (`covers()`, `ejecting()`), `scripts/closing.py` (`pr_gate()`) and `scripts/trackers/github.py` (`check_runs()`, `required_checks()`). These are the sensitive paths.
- The spec's *Contracts touched* names the new config keys, `gate=pr`, the tracker's optional `check_runs` and `required_checks()`, and the `MEMBER_LIFECYCLE` move `proposed → live`. They are built as approved, with no ledger line.

- IMPACT: minor — a host can newly set `[git] pr_checks` and `[commands] pr_rest` so its pull request's required checks gate a landing. Nothing changes for a host that sets neither.

- UNDONE: `landing._pr_red()` writes the member back to `live` (with `reproposes`) before it writes the `Scope: pr` FAIL. A process killed between the two leaves a live change with no red record, and the next run gates its remainder and proposes it again unpatched. Its named checks then go red again and the train puts it back in line, so nothing lands red, but a round is spent. Writing the FAIL first would need the gate record to tolerate a FAIL on a change still marked `proposed`. → seed: Write `_pr_red`'s FAIL before moving the change to `live`
- UNDONE: GitHub's rollup gives each check run its own `detailsUrl`, but `check_runs()` keeps only the word, so the red attempt names `<pr url>/checks` for every failing check. Keeping the URL would let the patch round's builder open the failing job's log directly. → seed: Keep each failing check's own link in a red pull-request attempt
- UNDONE: R7's `unknown` word on a merged pull request (head not the commit close pushed) is covered by `pr_gate()`'s pure test alone; the train's merged-past test covers `FAILURE` and `missing`. → nit: tests/test_land_pr.py: Add `unknown` to the merged-past parametrization {tests S low}
