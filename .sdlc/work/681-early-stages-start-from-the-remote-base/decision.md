DECISION: ESCALATE

## Why
The build looks sound, but D1 is a policy default (a test-budget raise), and this diff touches sensitive paths. That rules out CONFIRM, and I won't settle a policy call on the person's behalf. The reviewers' last round is all `VERDICT: PASS`. The only fix kept in round 1, the REFERENCE.md paragraph, was made. The remaining findings are nits the arbiter left as minor. The three real-remote steps the builder left for a person are also covered in the repo. Tests in `tests/test_base_pull.py` run against a local bare remote. Among them is a timeout test (R9), and `test_the_own_repo_leaves_new_code_for_the_person` covers the own-repo hand command (R12). No person step stands in for a test the repo could run.

## Open items
- None. The round-2 verdicts are PASS from code, security, test, behaviour and docs. The nits are F1, F2 and F4–F7 in `findings.md`, all minor.
- Security's Low finding stays open from round 1 and is not a CHANGE. A hostile remote's `remote: …` text can reach `why` verbatim.

## Decisions to confirm
- ESCALATED: D1: raising ship's SKILL.md budget from 488 to 491 lines and build's from 31,800 to 31,900 bytes is a policy default that the builder itself tagged `REASON: policy`. It also sits on a diff that touches sensitive paths, so only the person can decide it. Precedent exists in 210, 245, 254, 629 and 651, and the cost is small. The spec's Design does call for the Step 0 and `fresh` text.
  - OPTION: raise both budgets — about 100 bytes and 3 lines read on every run; each raise gets its reason in `tests/test_skills.py`.
  - OPTION: trim other prose in those skills to fit — no growth, but it edits text this change doesn't own.
  - WHY: R20 and the spec's Design need Step 0 and `fresh`'s paragraph to say it, and build had only 26 bytes of headroom.

## Acceptance check: `checks.md` — The docs say the base is pulled
Yes, rewrite parts of it before the landing, because a stacked train can fail it though the change is right. Two things can break it, and `"$SDLC_BASE"` is the way to fix both:
- **A count that another change moves.** `grep -qF '**Writes before a WAIT.** Eleven' AGENTS.md` and `'with no WAIT outside the eleven above'` fail if a change stacked ahead adds a twelfth write. Compare against `"$SDLC_BASE"`, for example by diffing the AGENTS.md lines this change added, or accept `Eleven` or a later count.
- **A phrase that spans a rewrap.** These are line-by-line `-F` greps on `.md` files:
  - the `AGENTS.md` lines
  - `**Starting from the remote's base.**` in `docs/REFERENCE.md`
  - `Its `pull`:` in `skills/ship/SKILL.md`

  A rewrap by another change can split them. Switch them to `grep -qzE 'a[[:space:]]+b' <file>`, as the other lines already are.

The `-z` greps on `sdlc.py`, `closing.py`, REFERENCE.md and the skills already allow whitespace, so they are fine.

## What the person should see at the landing
- SHOWN: after the pull, later steps (close's deploy and cleanup, `[review] sensitive`) read the base branch's config as the remote holds it. REFERENCE.md says so, and the change itself still can't lighten its own review.
- SHOWN: in the plugin's own repo, a pull that would change `RUNNING_CODE` paths (`scripts/`, `guide/`, `templates/`, `hooks/`, `.claude-plugin/`, `plugins/factory/`) is left as `state: left`. It prints the hand command `git -C <main> merge --ff-only <remote>/<base>`.
- SHOWN: an unreachable remote costs up to 30 s per command. Ship's conflict path runs `base` and then `resolve`, so it can cost two.
- SHOWN: `cmd_base` now reports `behind: None` on a trunk refusal where it used to report the count (F1). Nothing reads it on that path.
- SHOWN: the gate mirror's GitHub Actions budget runs out on 2026-12-31, so gates fall back to local runs after that.

## PERSON
- PERSON: the three real-remote checks from the spec's Verification — James, before the landing. They are a stale clone's `new` pulling, an unreachable `release.remote` giving `left` within 30 s, and a pushed `scripts/` edit leaving `main` unmoved with the hand command in this repo read in place.

## For the person at ship
- Look first at `scripts/closing.py`: `pull_base()`, `_fetch_base()`, `_ff_base()`, the `RUNNING_CODE` guard and `PULL_BASE_TIMEOUT`. Then look at `cmd_new`, `cmd_base` and `cmd_resolve` in `scripts/sdlc.py`, and at `train.py`'s `--begin` re-read of the tip.
- The change adds an eleventh write before a WAIT, the policy edit to AGENTS.md. The person approved it in the intent's Outcome (R20) and in the spec's *Contracts touched*.
- No published interface is touched beyond the new `pull` JSON key, which the spec's R4 names.

- IMPACT: patch — `new`, `base` and `resolve` now start from the remote's base, and `base`/`resolve` JSON gains a `pull` key. Nothing a holder of the previous release must do changes.

No `notes.md` exists, so there are no undone items. The prompt names no irreversible paths, so there is nothing to recover.
