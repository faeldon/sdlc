DECISION: ESCALATE

**Why:** Both fixes are built and tested. Each test fails without its fix, and the builder showed this by removing each fix. Round 1 is `VERDICT: PASS` from both reviewers, with only wrap-width nits, and the gate is green. The one open default, D1, is the release impact. It is tagged `policy`, and I may not settle or confirm a policy default, so it goes to the person.

## Open items
- None. The five nits (F1–F5, from the code and docs reviewers) are all long lines, and `findings.md` marks each `minor`.

## Decisions to confirm
- ESCALATED: D1: the release impact (`patch` or `minor`) is policy, so only the person can decide it. A host's existing multi-line checks can now fail where they passed before, which is the host-visible change the choice turns on.
  - OPTION: patch — a check now fails only where it should already have failed, and REFERENCE.md says so. No open change has a `checks.md`, and closed changes' checks are never rerun.
  - OPTION: minor — a host's existing checks can start failing, which a minor flags as a visible change.
  - WHY: the intent recommends `patch`, and the builder took it as the default.

## Other reasons
- None. D1 is the only reason to escalate.

## What the person should see at the landing
- SHOWN: `cmd_accept()` runs `_sh("set -e; " + command)`, so every acceptance check now runs under errexit, and the precheck and the train's recheck follow it — `_sh()` and its pinned copy in `trackers/command.py` are unchanged, so a host's other commands run as before.
- SHOWN: `skipped_reviews()` reads a reason whose first word is `none`, `n/a` or `na` as no skip, so 627's line keeps behaviour review — it also applies to a bare `- SKIP REVIEW: none (…)`.
- SHOWN: the builder's own `SKIP REVIEW: behaviour: none (…)` line in `build/round-1.md` is the form this change reads as "keep behaviour review" — behaviour review stays in the panel for this change.

## For the person at ship
- Look first at `scripts/sdlc.py` `cmd_accept()` and the `ERREXIT` constant, then `scripts/run_records.py` `_says_none()` and `skipped_reviews()`.
- The tests are in `tests/test_acceptance.py` and `tests/test_run_records.py`.
- The docs are `templates/checks.md`, its copy in `plugins/factory/agents/builder.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`.
- `scripts/sdlc.py` and `templates/checks.md` don't change a published interface the person hasn't approved. The intent's *Contracts* section keeps `_sh()` as it is.

- IMPACT: patch — a check fails only where it already should have, and a kept review is no longer misread as a skip. The person confirms this under D1.

## Undone items
- `notes.md` doesn't exist, so there are no `- [ ]` items.

## How to recover
- RECOVER: templates/checks.md: fix forward: a revert only restores the old wording in this repo's template. A host's copy in `.sdlc/templates/` is its own and is not touched, and a checks file already written from the template stays as written. A follow-up change would edit the template again.
