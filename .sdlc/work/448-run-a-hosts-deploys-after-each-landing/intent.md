---
id: 448
slug: run-a-hosts-deploys-after-each-landing
tier: 2
impact: minor
stage: shipped
created: 2026-12-18
opened: 2026-12-18T11:21Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-17
depends_on:
serves: [O2, O3]
origin: host
closes: [446]
---

# 448 — Run a host's deploys after each landing, and stop a build for a person's deploy its slow gate needs

## Problem

A host whose changes need deploying after they land has nowhere to say so. It set a
`[commands] land_deploy` key, meaning a command that runs a landed change's deploys from the main
checkout, after its close and before the next change's close. Neither `sdlc.py` nor `factory.py`
reads that key: `sdlc.py config` warns it is unknown, and `/sdlc-factory:land` closes the change
and stops. Nothing runs the deploy or tells the person one is owed, so owed deploys are forgotten
until something downstream fails (#446, 2026-12-18-17).

The only host commands close runs today are `close_list` and `close_cleanup`
(`scripts/closing.py`, `close_cleanup_runs`). Those are what a closed change left behind and how
to remove it, not a deploy of what landed, and a landing train never runs a host command between
one change's close and the next.

A second gap is in the build, not the landing. A builder names a step only the person can do as
a `- PERSON:` line, for example an admin-only deploy that creates the tables the host's slow
check (`[commands] build`) reads. By design such a step stops nothing while building: the
approver judges the rest as if it were done, and the landing's question shows it. When the step
must happen before the slow gate, the change goes through every review round to READY and only
fails at the train's `build` step on the tip, which stops the whole train. The builder knew, and
said so, but nothing in the build asked the person in time.

## Outcome

- A host can name a deploy command the landing runs from the main checkout after each change's
  close, with `{id}`, once a change, in landing order. It is unset by default, so a host that
  names none sees no difference.
- What the deploy's exit means is the host's to say:
  - exit 0 goes on to the next change;
  - one exit the host marks as "a person's step is owed" stops the train with that change
    landed, and shows the command the person types. That appears in the landing's report, and
    on the board and in `status` until it is done;
  - any other failure stops the train with its last line, and is never retried.
- A builder's `- PERSON:` step marked as needed before the slow gate stops the build at that
  point and asks the person, instead of failing at the landing.
- `sdlc.py config` knows the new key, and every doc that lists config keys says what it does.
- **Moves O2:** a landed change's deploy is never silently owed.
- **Moves O3:** a person's step the slow gate needs stops the build where the person can do it,
  not the train at its tip.

## Adds or removes

It adds one host command to the landing train (the deploy), with its exit contract, and one
stop in the build loop for a person's step marked as needed before the slow gate. Removing
something would not do instead: no existing command runs between closes, and `close_cleanup` is
a removal behind close's question, not a deploy. The spec should weigh whether the deploy runs
inside `sdlc.py close` (so a hand close runs it too) or only in the factory's train. It should
also weigh whether "before the slow gate" is a marker on the `- PERSON:` line or a separate line
shape.

## Affected

- **Area:** the factory's landing train and build loop, and core's config and close.
- **Files & components:** `plugins/factory/scripts/landing.py` (the train's step after `close`,
  its stops and report), `plugins/factory/scripts/factory.py` (`PERSON_RE`, `verdicts`' next
  step, `ready`), `scripts/sdlc.py` (`CONFIG_KEYS`/defaults, possibly `closing.py` if close runs
  it), `scripts/board.py` and `status` (the owed deploy), the factory and land skills,
  `docs/REFERENCE.md`, `plugins/factory/README.md`, tests.
- **Downstream:** every host's landing, and the board's and `status`' Needs you, which gain the
  owed deploy.
- **Contracts:** the landing's WAIT and what its yes approves (a new host command run after it,
  which the question must name); a host command runs only where AGENTS.md lists such a run
  (`_run_check()`, `open-seed`, `shots`, `land-check`'s probe), so this adds one more and the map
  must say so; `child_env()`/`host_env()` for the command's environment; `landing.py` and
  `closing.py` are `[review] sensitive`; Windows rules for a host command (`_sh()`, utf-8).

## Constraints

- No deploy runs without the landing's yes naming it. Autopilot's treatment of it is the spec's
  to decide, and the default is to stop.
- Never retried on its own: a deploy can have effects outside the repo.
- A change that closed stays closed whatever the deploy does. A failed deploy is a stop, never an
  ejection or an undo.

## Open questions

- ~~Does the deploy belong to `sdlc.py close` (run by hand closes too, behind close's question) or
  to the factory's train alone?~~ Resolved: in `sdlc.py close`, after the push and before the cleanup (spec R2).
- ~~How does the host mark the "person's step owed" exit: a fixed exit code it names in config, as
  `[park] exit` does, or a line it prints?~~ Resolved: a last stdout line `SDLC-OWED: <command>` (spec R4).
- ~~How does a builder mark a `- PERSON:` step as needed before the slow gate: a prefix on the
  line, or a line of its own?~~ Resolved: a `[before build]` marker inside `- PERSON:` (spec R15).
- ~~What does autopilot do at an owed deploy: stop the run, or land the rest and report it?~~
  Resolved: it ends the run (spec R14).
