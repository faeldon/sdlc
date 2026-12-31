DECISION: READY

## Why
All five reviewers passed round 1, and the gate record is PASS. R1–R9 each have a test that fails without the change. R10–R12 have `checks.md` sections that only a revert could fail. The one write on GitHub, `allow-auto-merge`, is in the approved spec (R8, R9). It refuses unless the tracker is GitHub's, GitHub can be read, and the account is an admin, and only setup's `allowed-tools` holds its rule. The builder's three person-only steps (a scratch GitHub repo, a version-bump rerun, and the paid `run-cases` for `setup`) stand in for nothing the repo could run, because the fake-`gh` tests cover those paths.

## Open items
- None. Every reviewer's NIT is minor and already in `findings.md`.

## Decisions to confirm
- CONFIRM: D1: The build put the auto-merge clause's Step 4–6 detail in `drafts.md`, not `SKILL.md` as R11 words it, to keep setup's `SKILL.md` at its 150-line budget. `SKILL.md` keeps the rule, `allow-auto-merge` and "who may land directly". This is a placement choice with no behaviour change. The code reviewer judged it fair, and the `checks.md` greps follow the text. The person's yes at the landing is enough.
- CONFIRM: D2: `allow-auto-merge` exits 1 when the `PATCH` succeeds but the read-back still says off or unknown. That follows R8's "`on` is what the re-read says", so a setting that didn't take never reads as success. This is a small policy call, so I'm leaving it for the person's yes.
- D3 is a `finding` line, so it needs no ledger line. `pr-check` now makes a few more GETs on every run.

## What the person should see at the landing
- SHOWN: D3: plain `pr-check` now makes two or more extra GETs, and `land-check` and `train --begin` run it before each landing. The cost is a few seconds.
- SHOWN: F4 (security, low): the auto-merge clause's preview doesn't name the `owner/repo` that `gh` resolved from the checkout's remotes. That matters on a fork with several remotes. The account must still be an admin there.
- SHOWN: F3 (docs): `drafts.md` Step 5 doesn't say whether `allow-auto-merge` still runs when `--check` refused and no commit was approved.

## A check only the person runs
- PERSON: On a scratch GitHub repo you own, run `/sdlc:setup` with *Allow auto-merge* off and no ruleset. The question should show the clause, and the setting should be on after the yes. Then rerun with a ruleset requiring one review, and `auto-merge waits on` should read `met` (the maintainer).
- PERSON: On a repo already on `land = "pr"` with `direct` unset, bump the version. The nudge should show and the yes/no question should be asked once. A no writes `direct = "none"`, and the next run asks nothing (the maintainer).
- PERSON: Run `sdlc.py run-cases` for the `setup` case. It is a paid run (the maintainer).

## For the person at ship
Start with `scripts/land_change.py` (`_pr_defaults()`, `pr-check --setup`), then `scripts/sdlc.py` (`direct_unchosen()`, `DIRECT_NOBODY`, `cmd_allow_auto_merge`) and `skills/setup/drafts.md`'s *The auto-merge clause*. The published `[git] direct` value `"none"` and the GitHub setting write are both approved in the spec (R1, R8, R9).

- IMPACT: minor — a host can newly set `direct = "none"`, and setup now offers pull request defaults and can turn on auto-merge. Nothing that already works changes.

## Undone items
`notes.md` doesn't exist, so there are no `- [ ]` items to dispose of.
