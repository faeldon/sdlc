---
id: 782
slug: setup-applies-pull-request-defaults
tier: 2
impact: minor
stage: shipped
created: 2026-12-31
opened: 2026-12-31T02:37Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-39
depends_on:
serves: [O1]
origin: self
closes:
---

# 782 — A yes to pull requests at setup brings direct landing for admins and working auto-merge

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

On a repo on GitHub, setup already asks whether changes should land through pull requests. A yes
writes `[git] land = "pr"` and stops there, which leaves an admin without two things they would
expect, and setup mentions neither:

- **Landing directly.** `[git] direct` stays unset, so `/sdlc:close` offers only a pull request, even
  to an admin. Setup never asks about the key or names it.
- **Auto-merge.** Close asks GitHub for auto-merge on every pull request it opens. That works only
  with *Allow auto-merge* on in the repo's settings, and with something for the pull request to wait
  on, such as a required check. `pr-check` advises the setting, and says nothing when the base branch
  requires nothing. So a person can turn the setting on and still merge every pull request by hand.

They find out about both only by asking, after setup has said everything is ready.

## Outcome

- Landing through pull requests stays one question in setup, asked on a repo on GitHub. Beside it,
  setup shows what a `pr` answer brings, so one answer settles all of it.
- After a `pr` answer, the config setup writes holds `direct = "admin"` beside `land = "pr"`, shown in
  setup's approval like every other edit. An admin's next `/sdlc:close` offers `yes, land it
  directly`, and an account below admin sees the question it sees today.
- Setup turns *Allow auto-merge* on when it is off and the account may change it, only behind an
  approval that names that change on GitHub. When it can't, it says what to turn on and where.
- `pr-check` and setup say when the base branch requires nothing, so auto-merge would have nothing to
  wait on, and what would fix it. They add no rule themselves, and they say that a required check can
  also refuse an admin's direct landing.
- A repo already on `land = "pr"` with `direct` unset is offered the same defaults once, on an
  update. Nothing changes there until its person says yes.
- Setup's report says who may land directly and whether auto-merge will work.
- **Moves O1:** a repo that picks pull requests at setup can use both without finding a key or a
  GitHub setting on its own.

## Adds or removes

It widens a question setup already asks and adds one write on GitHub, the auto-merge setting. A
change of default would do the config half with less, by reading an unset `direct` as `admin`. That
would let admins push directly in repos that never chose it, so the choice is written where it can be
seen. The missing-check warning is a fact from `pr-check`, not an instruction in the skill.

## Affected

- **Area:** setup, `pr-check`, and the GitHub tracker
- **Files & components:** `skills/setup/drafts.md`, `skills/setup/SKILL.md`,
  `skills/setup/pull-request.md`, `scripts/land_change.py` (`cmd_pr_check()`),
  `scripts/trackers/github.py`, `scripts/sdlc.py` (`readiness`, `setup_nudge()`),
  `docs/REFERENCE.md`, `docs/FEATURES.md`, their tests and the `setup` case's fixture
- **Downstream:** every host on GitHub: a first setup sees the wider question, and one already on
  `land = "pr"` is offered it once
- **Contracts:** setup's WAIT; `readiness`'s `complete` errs towards false; `drift()` and the nudge
  leave none behind when nothing changed; `pr-check` changes nothing; narrow `allowed-tools`

## Constraints

- An unset `[git] direct` keeps meaning that nobody is offered a direct landing.
- `pr-check` stays read-only, on the repo and on GitHub.
- A setting on GitHub is changed only after a chosen yes that names it, never for a repo tracked
  locally, and never by a session-start hook, close, or the factory.
- Setup adds, edits or removes no ruleset, required check or branch protection.
- A repo that answered `local` isn't asked again.
- Whoever declines the defaults isn't asked about them again.

## Open questions

- ~~How is a declined direct landing recorded, so an update asks once?~~ Resolved: in the config, as
  `direct = "none"`, a new value meaning nobody. An unset key keeps meaning nobody too (R1, R2).
- ~~Does auto-merge get its own approval, or a clause in setup's one WAIT?~~ Resolved: a clause in
  that WAIT's question, named in each yes option's preview with how to undo it (R11).
- ~~Does what `pr-check` reads tell required reviews apart from a base branch that requires
  nothing?~~ Resolved: yes, once it also reads the required review count (R5).
- ~~*Allow auto-merge* covers the whole repo. Is turning it on for everyone right?~~ Resolved: yes,
  behind a yes that says it covers the whole repo. GitHub's own requirements still decide what
  merges (R11).
