---
id: 708
slug: pr-landing-remote-check-is-the-gate
tier: 2
impact: minor
stage: shipped
created: 2026-12-30
opened: 2026-12-30T08:34Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-33
depends_on:
serves: [O5]
origin: self
---

# 708 — A pull-request landing lets the remote check be its gate

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Where the base branch lands through pull requests (`[git] land = "pr"`), a factory landing runs the
host's suite up to three times for one change. The train gates the stack's tip locally with
`[commands] check` before anything is pushed (`train.py`, its `gate` step). Pushing the change's
branch then starts the host's CI on the pull request, which in this repo runs the same suite
(`.github/workflows/check.yml`). Once GitHub merges it, CI runs a third time on the base branch.
The first landing through a pull request here, 706 on 2026-12-30, showed all three: about 18
minutes of local gate, then two full Actions runs. The Actions runs cost money, and the local
gate holds a machine slot for work GitHub repeats. The plugin has no way for a host to say that
its remote check is the one that blocks a landing, so it can only gate locally and in full.

## Outcome

A host that lands through pull requests can name its remote check as the landing's gate. For such
a host, a factory landing by pull request runs locally only what the host says CI doesn't run,
proposes the change, and treats the pull request's check as the gate: a change whose check is red
is not finished, and is handled as a red gate is today. `sdlc.py pr-check` says whether the remote
requires that check, so a host is told when GitHub would merge without waiting for it. A host that
names nothing lands exactly as now. A `land = "local"` landing and a direct landing under `pr` run
the local gate in full, unchanged. The docs say how a host avoids the run on the base branch after
a merge, for a host that wants to.

## Adds or removes

It adds a way to name the remote check as a pull-request landing's gate, a reading of whether the
remote requires it, and the train's handling of that check's result. It removes the full local
gate from that one path. Removing the local gate outright would not do: a direct landing, a local
landing and a host with no CI have nothing else, and `claude plugin validate` runs on no runner.
The existing `[commands] land_rest`, which runs what a round check left out, may already be the
shape for "what the remote check leaves out": the spec says whether to reuse it or why not.

## Affected

- **Area:** the factory's landing train; core's pull-request landing and `pr-check`.
- **Files & components:** `plugins/factory/scripts/train.py` (the `gate` and `wait` steps),
  `plugins/factory/scripts/landing.py`, `scripts/closing.py` (`pr-check`), `scripts/pr_reading.py`
  (what GitHub says of a pull request's checks), `scripts/sdlc.py` (config keys),
  `docs/REFERENCE.md`, the factory's README and land skill (`pr.md`), and this repo's own
  `.sdlc/config.toml` and `.github/workflows/check.yml` if it takes the option up.
- **Downstream:** every host on `land = "pr"` that runs the factory. Off by default, so none
  changes until it names a check. Autopilot and a self-approving batch always propose, so they
  reach this path too.
- **Contracts:** AGENTS.md, *Landing through a pull request* (the plugin never merges, approves or
  changes a setting on GitHub), *The factory* (`_run_check()` is the one place a host's command
  runs; a record is a verdict only while the ledger vouches for it), *A train patches in place*,
  *Autopilot* (what it never lands), *Only the named steps push*, and the lifecycle tables for a
  train and a proposal, where a new state or guard is declared.

## Constraints

- Pull-request landings only: nothing changes for `land = "local"` or a direct landing.
- Off unless the host names its check: a host that sets nothing sees no difference.
- The plugin never edits a ruleset or branch protection, and never merges a pull request.
- A change is never finished on a red or missing remote check where the host named one.
- A remote check that can't be read is unknown, never passed.
- Autopilot is never given a lighter gate than a person's landing gets.
- No new `claude` session and no new paid run is added to a landing.

## Open questions

- ~~How does a host name its check: a new key, or an existing one such as `land_rest` given a second
  meaning?~~ Resolved: two new keys, `[git] pr_checks` and `[commands] pr_rest`; `land_rest` keeps
  its one meaning (spec R1).
- ~~What runs locally before the push?~~ Resolved: the leak scan, then `pr_rest` if set (spec R4).
- ~~In a train of several changes, is each pull request's own check enough, with no gate at the
  tip?~~ Resolved: yes; the local remainder still runs once at the tip (spec, Design).
- ~~Who answers a red remote check?~~ Resolved: a person's train patches it; a change with an open
  pull request is never ejected, the train stops instead (spec R9, R10).
- ~~The third run, on the base branch after a merge: document how a host skips it for a merged pull
  request whose check passed, or leave it out of this change?~~ Resolved: documented, not written
  (spec R15).
- ~~If the remote doesn't require the named check, does the landing refuse, or fall back to the
  full local gate with a warning?~~ Resolved: it refuses until the ruleset requires each named
  check (spec R12).

- **Moves O5:** a pull-request landing costs a host one run of its suite where it cost up to
  three, and holds no local slot for the gate.
