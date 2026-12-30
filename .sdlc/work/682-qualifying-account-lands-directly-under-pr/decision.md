DECISION: ESCALATE

## Why
Every requirement R1–R21 has a named test or a `checks.md` section. The round's gate is green, all five reviewers returned PASS, and the builder showed each test failing when the code was broken. One Medium security finding is still open: the direct yes doesn't fix which commits it pushes. A direct landing is the one way past pull-request review, so the person should decide whether that gap lands as built.

## Open items
- Medium, security reviewer: `direct.approves` hashes only the deploy, the cleanup and the way, so it doesn't bind the commits the preview lists.
- The nits (code F1, F2; security F3; test F4; docs F5, F6) are all marked minor in `findings.md`, and none is a run-stopper. They need no `notes.md` line.

## Decisions to confirm
No `decisions.md` exists, so there are no blocking decisions or defaults.

## Reasons I escalate
- ESCALATED: look: `scripts/closing.py: _direct_key()` / `_land_direct()` — A commit added to the change's branch between `--check` and the run would be pushed straight to the base branch, and no pull request review would see it. The reviewer's fix is to add the change's commit to what `_direct_key()` hashes, as `_commands_key()` does for a fold's tip, and to refuse when `refs/heads/<branch>` no longer matches. You can accept it as built, file it in the register, or send it back for the fix.
  - RISK: medium: a commit made on the branch after the yes could reach the base branch unreviewed. Only a local process running as the same user could make it, and `land = "local"` has the same gap.

I checked the two live steps you named and neither stands in for a test the repo could run:
- **R4:** the custom-role read needs a real organisation repo. An unknown role is never offered the direct landing, and `test_permission_reads_the_viewer_s_role_and_nothing_else_counts` covers that fallback.
- **R11–R13:** `tests/test_direct_landing.py` already covers the landing, a `pre-receive` hook refusal, a remote that moved after the fetch, and a push that failed but landed. The live pass only confirms GitHub's own wording and rulesets.

## What the person should see at the landing
- SHOWN: This change makes `_push_direct()` a new caller of `_push()` that pushes the base branch whatever `[git] push` says — it changes the *Only the named steps push* rule. It stays unforced, targets only `refs/heads/<base>`, and is covered by `test_only_the_named_steps_push`.
- SHOWN: `[git] direct` is no security boundary; GitHub's reply to the push decides — REFERENCE.md says so in words.
- SHOWN: Low, security reviewer: `gh repo view` picks the repo by gh's own rules, while the push goes to `release.remote`. In a fork layout the role read and the push target can differ, which only changes who is offered the answer. A one-line REFERENCE.md mention would cover it.
- SHOWN: Low, security reviewer: a second `close` of the same change started while the first push is in flight would forget the record. The first run still finishes from memory, so nothing is lost.
- SHOWN: The builder re-wrapped two docstrings (`closing.py`, AGENTS.md's push bullet), so the AGENTS.md diff is noisy.

## A check only the person runs
- PERSON: R4: on an organisation repo with a custom role, run `gh repo view --json viewerPermission` once. Confirm the role reads as one of the five values, or that it falls back to none. The maintainer runs it.
- PERSON: R11–R13: land one change directly against GitHub, once with no ruleset and once with a ruleset that refuses a direct push. The first should land and finish. The second should be refused with nothing recorded. The maintainer runs it.

## For the person at ship
Look first at `scripts/closing.py`: `_direct_offer()`, `_land_direct()`, `_push_direct()`, `_finish_direct()` and `_resume_direct()`. Then look at `run_records.py`'s `PROPOSAL_LIFECYCLE`.

The spec's *Contracts touched* names the changed *Only the named steps push* rule. The approved spec is where you approved it, and the question's words say so.

- IMPACT: minor — a holder of the previous release can newly be offered `yes, land it directly` by setting `[git] direct`. With the key unset, nothing changes.

## Undone items
`notes.md` doesn't exist, so there are no unticked items.

## How to recover
The prompt names no irreversible paths.
