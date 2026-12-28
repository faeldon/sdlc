---
id: 652
slug: checks-written-to-run-unattended
tier: 2
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T03:01Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-12
depends_on:
serves: [O6, O3]
origin: self
---

# 652 — Acceptance checks are written so the factory can run them itself

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The factory runs a change's acceptance checks unattended only when every command passes the
read-only list (`read_only_command()`, `plugins/factory/scripts/landing.py`); otherwise the precheck
holds them and the person runs them, behind a harness prompt, before the train commits. In 556-644,
43 changes had checks: the precheck held 40 and passed 2, and all 95 accept runs passed (56 by the
person, 37 by the train). Today's list passes 6 of those 112 checks. The first refusal was `$` 18
times, `<` 13, a program off the list 6 (`!` 5, `tr` 1), `\` 2 and `(` 1.

Much of it is the plugin's own advice: `templates/checks.md:17` and
`plugins/factory/agents/builder.md:138` tell a check pinning prose to join lines first,
`tr -s '[:space:]' ' ' < <file> | grep -qF '…'`, a shape the list refuses twice over. Nothing tells
the builder its check will be held, so it finds out only when the person is asked. The cost is a
harness prompt per change (56) and the odd stop at accept (642's 11 minutes), and autopilot holds
every change with an off-list check (`hold_causes()`, `plugins/factory/scripts/autopilot.py`), 41
of the 43.

## Outcome

- The checks template and the builder's checks guidance prescribe only shapes the read-only list
  passes, each tried on BSD and GNU grep: a short token, `grep -qF 'token' <file>`; a phrase across
  a rewrap, `grep -qzE 'a[[:space:]]+b' <file>`; absence, `grep -cF 'x' <file> | grep -qx 0`, which
  fails on a renamed file where `! grep` passes. `tr … <` is gone from both.
- A build whose `checks.md` holds a command the list refuses, other than one naming `"$SDLC_BASE"`,
  doesn't reach `stage: test` as it stands: the factory tells the builder which check and why, in
  the loop, and the builder rewrites it or says why it can't (then the person runs it, as today).
- The precheck then passes such a change's checks unattended, so `train --begin` names no accept
  for it and the person's pre-commit run disappears; the train's stacked recheck stays the one run
  after the yes, as today.
- A check naming `"$SDLC_BASE"` stays with the person, and the list widens for no `$(...)`, loop or
  `case`: a check is agent-written, its output reaches a public repo, and `cat "$(…)"` could print a
  file from outside the checkout into history.
- Tests fail without each: the template's and builder.md's example shapes pass
  `read_only_command()`; a `checks.md` with a `tr … <` check is refused at the step the spec names,
  naming the check; one naming `"$SDLC_BASE"` is not; the precheck passes a change whose checks are
  all on the list.

## Adds or removes

Adds one refusal in the build loop and rewrites two pieces of advice; removes a person's step from
most landings. Widening the list to fit the checks builders write now was turned down, as above:
the list is the safety, and the shapes it passes already say everything those checks say.

## Affected

- **Area:** acceptance checks in factory builds: the builder's guidance, the build loop's handback,
  the precheck, the landing's accept step, and autopilot's hold on off-list checks.
- **Files & components:** `templates/checks.md`, `plugins/factory/agents/builder.md`,
  `plugins/factory/scripts/factory.py` (the loop step that refuses, `verdicts`/handback),
  `plugins/factory/scripts/landing.py` (`read_only_command()`, read only), tests, the factory
  README's account of prechecks, and the reference doc's account of checks if its words go false.
- **Downstream:** hosts' acceptance checks written by the factory builder; a host's own hand-written
  checks are untouched; `/sdlc:ship` still runs every check behind its prompt.
- **Contracts:** core `sdlc.py` never imports the factory, so the refusal lives in the factory, not
  in core `vet`; no agent but the builder runs `checks.md`; acceptance checks are never rerun by a
  later change.

## Constraints

- No widening of `READ_ONLY_PROGRAMS` beyond what the spec names and the security reviewer weighs.
- Builds by hand (`/sdlc:ship`) and a host's own checks run exactly as today.
- 648 changes the same lines of `templates/checks.md` and `builder.md` (checks run under errexit);
  whichever lands second keeps both.

## Open questions

- ~~Which step refuses: `verdicts` naming a rework before the approver, or `stage <NNN> test`
  refusing the handback?~~ Resolved: neither; the existing `fix` step, named by `verdicts` in the
  same round before the gate and review (spec R5, R6). The handback can't refuse after
  `decision.md`, and a kept line costs a review round.
- ~~Should the list gain `tr`, `<` from a path inside the checkout, or `\` line continuation?~~
  Resolved: no; the prescribed shapes make them unneeded (spec R10).
- ~~Does autopilot's hold on off-list checks change?~~ Resolved: no (spec R10).
