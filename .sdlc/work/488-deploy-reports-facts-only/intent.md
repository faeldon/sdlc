---
id: 488
slug: deploy-reports-facts-only
tier: 2
impact: major
stage: shipped
created: 2026-12-20
opened: 2026-12-20T04:41Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-25
depends_on:
serves: [O6]
origin: host
---

# 488 — The landing's deploy reports facts only: deploying, or stopped with its exit and last lines

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Close runs a host's `land_deploy` once, after its push (`_step_deploy()` in `scripts/closing.py`),
and reads meaning into what it does. A last stdout block of `SDLC-OWED: <command>` lines makes it
`owed` with `steps` (`deploy_outcome()`, `DEPLOY_OWED_RE`); any other non-zero exit is `failed`;
and the record written at the `Close` commit (`DEPLOY_RECORD`, `sdlc-deploy.json` in the git
common dir) reads `pending` until the deploy returns. Each reading is an assumption about the
host's deploy, and each misleads where it is wrong:

- A host deploy that hands over to the person in its own words (exit 77 and a JSON line naming
  the person's command) reads as `failed`. Its board card says to fix it and run it by hand when
  nothing needed fixing, followed by `OWED_HINT`, a paragraph meant for the deploy's author, not
  the person reading the card.
- `pending` says the close stopped before its deploy ran, and advises a rerun or a run by hand,
  while the deploy is still running. Following that advice starts a second deploy beside the
  first.

Seen in another repo: an exit-77 handoff read as failed, and the pending card was shown while the
deploy ran. No host is known to print the `SDLC-OWED:` marker: the one host whose deploy hands
over says so in its own output.

## Outcome

The deploy record says only what happened, in two states, and the host's own output says what it
means:

- **deploying**, from the `Close` commit until the command returns, shown with its command and
  since when. Close holds a lock in the git common dir for the deploy's whole life; `status` and
  the board try it read-only, as `train_run_held()` tries the train's run lock. Held is deploying.
  Free with no outcome recorded says close stopped before the deploy finished, and to rerun
  `/sdlc:close NNN`. No clock decides which.
- **stopped**: a non-zero exit, a timeout, or never run (a refused push, with why), shown with its
  exit and its last lines verbatim, then `sdlc.py deployed NNN` once the person has done what
  they say.

Exit 0 removes the record, as now. A deploy past `DEPLOY_TIMEOUT` is killed with its whole process
group, never its shell alone, and is stopped. A stopped deploy stops the landing train and holds
the next close, as `owed` and `failed` both do now. A rerun still never runs a deploy twice.

## Adds or removes

Removes more than it adds. Removed: the `SDLC-OWED:` marker and its parsing (`deploy_outcome()`,
`DEPLOY_OWED_RE`), `steps` and `deploy_steps()`, the `owed`, `failed` and `pending` states, the
board's `OWED_HINT` and its guessed advice, and the land skill's owed-steps wording. Added: one
lock held for the deploy's life, read-only by `status` and the board, and the kill of the deploy's
process group on timeout. Removing the record instead would not do: it is what makes a crashed
close visible, keeps a rerun from deploying twice, and holds the train behind an unfinished
deploy. The marker's removal is a retired contract: it gets an entry in
`.sdlc/deprecations.toml` and the release note, and a host still printing it sees its lines
verbatim on a stopped card.

## Affected

- **Area:** close's deploy step and its record; the factory's landing loop; the board and
  `status`.
- **Files & components:** `scripts/closing.py` (`_step_deploy()`, `deploy_outcome()`,
  `_open_deploys()`, the lock), `scripts/sdlc.py` (`DEPLOY_RECORD`, `deploy_steps()`,
  `deploys_of()`, `cmd_deployed()`, `status`), `scripts/board.html` (the deploy card,
  `OWED_HINT`), `scripts/board.py`, `plugins/factory/scripts/landing.py` (`_deploy_stop()`, the
  stop's wording), `plugins/factory/skills/land/SKILL.md`, `docs/REFERENCE.md` (the deploy
  section), `.sdlc/deprecations.toml`, and their tests.
- **Downstream:** every host that sets `land_deploy`; the factory's landing train, which stops on
  the deploy's state; the board and `status`, which show it; the person, who reads the card and
  runs `sdlc.py deployed`.
- **Contracts:** `scripts/closing.py` and `landing.py` are `[review] sensitive`; close's rule that
  a deploy runs once and is never retried; the deploy record's shape, read by the factory's
  `deploys_of()` copy; the `SDLC-OWED:` marker documented in REFERENCE.md is a host-facing
  contract this retires; the Windows rules (no `os.killpg` at the top of a script, a process
  group made portably).

## Constraints

- A deploy runs at most once per close, rerun included; nothing here may make a rerun deploy.
- A crashed close stays visible: free lock and no outcome is never read as done.
- The lock is held by close alone; `status` and the board only try it, read-only, never creating
  it, as `train_run_held()` does.
- The host's lines are shown verbatim, never interpreted.
- Runs on Windows: killing the process group has a Windows form or a stated fallback.

## Open questions

- ~~Where the lock lives and how its holder is known: one lock per deploy (keyed by change) or one
  for close's deploy step, and whether `_main_lock()` already held through the deploy serves.~~ Resolved: one lock per deploy, `sdlc-deploy.<NNN-slug>.lock` in the git common dir, its holder known by holding it; `_main_lock()` is let go before the deploy (spec R5, R7)
- ~~How many last lines a stopped card shows, and whether stderr and stdout are both kept.~~ Resolved: the last 20 non-empty lines of each stream, kept apart, each cut to 300 characters (spec R2)
- ~~Whether a record written by an older plugin (`owed` with `steps`, `failed`, `pending`) is read
  as stopped, with its lines, so an upgrade mid-deploy leaves nothing unreadable.~~ Resolved: `owed` and `failed` read as stopped, `pending` as deploying and started, never rerun, through one listed shim (spec R15, R16)
- ~~How "never run" reads on a refused push, now that there are no `steps`: its command and why.~~ Resolved: stopped, with `exit: null`, its command and `why` (spec R4)
