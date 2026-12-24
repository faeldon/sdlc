---
id: 536
slug: pr-state-on-board-and-status
tier: 2
impact: minor
stage: shipped
created: 2026-12-22
opened: 2026-12-22T13:33Z
updated: 2026-12-24
shipped: 2026-12-24
idea: 2026-12-22-16
depends_on: [535]
serves: [O3]
origin: self
---

# 536 — The board and status show each pull request as GitHub has it, and teammates' open ones

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

527-land-through-a-pull-request lands a change through a pull request when the base branch's
`[git] land` is `"pr"`. While it waits, `status` and the board say what it waits on through
`proposal_said()` in `scripts/sdlc.py`, which reads the change's entry in the `PROPOSALS` record
alone: what close last saw, never what GitHub says now (the board's `entry["proposal"]` in
`scripts/board.py` is the same call). So between two runs of `/sdlc:close` a person can't tell
from the board or `status` whether their pull request was approved, whether its checks went red,
whether it now conflicts or has fallen behind its base, or whether it merged and only needs close
to finish it. Each of those is a trip to GitHub, or a close run just to find out.

Nor can they see what anyone else has open. A teammate's change in review, on a branch this machine
has no worktree for, appears nowhere: the board's cards come from the changes `change_dirs()` finds
in worktrees, and a branch with no worktree is no change `column()` places.

The tracker can already read a pull request as GitHub has it: `proposal()` in
`scripts/trackers/github.py` gives its state, approvals, checks, mergeability and auto-merge. And
`base_ci()` in `scripts/ci_reading.py` already shows how such a reading reaches `status` without a
network call on every read: a cache in the git common dir (`CI_CACHE`), read again from the
tracker at most once in `CI_EVERY` per tip.

## Outcome

- With `land = "pr"`, `status`'s line for a proposed change and its board card say what GitHub says
  of its pull request: in review, approved (and by how many), changes requested, its checks
  passing, failing or running, conflicting, behind its base, or merged and waiting on close, each
  with the step that moves it on and the pull request's link. A test on the fake `gh` proves each.
- The reading is the tracker's `proposal()`, cached in the git common dir as `base_ci()` caches CI,
  and read again at most once in a set interval per pull request and head; neither `status` nor any
  poll of the board calls the tracker more often than that. A tracker that can't be read leaves the
  line as close last saw it, saying the reading is unknown and why, and never fails `status` or the
  board.
- A teammate's open pull request on a change branch with no worktree here shows on the board as a
  card of its own, never a change `column()` places, as a seed draft's card is
  (`seed_drafts()`), and in `status` beside 535-checkout-from-remote's `■ On the remote` lines,
  with its state and the command that checks it out.
- The board still writes nothing, serves `127.0.0.1` alone, and builds every node with
  `textContent`. Nothing changes with `land = "local"` or with no tracker.
- **Moves O3:** a person sees whether their pull request is ready, red or out of date, and what
  their teammates have open, without leaving the board or running close to find out.

## Adds or removes

It adds one cached reading of a pull request, its words in `proposal_said()` (or beside it), and a
card on the board for a branch with no worktree. It removes nothing: the record close keeps stays
the one source of what close did, and the new reading only says what GitHub says now. Reading the
tracker on every `status` instead, with no cache, would be simpler but would put a network call
on every read, which `base_ci()` was built to avoid.

## Affected

- **Area:** `status` and the board, the readers of a change waiting on its pull request.
- **Files & components:** `scripts/sdlc.py` (`proposal_said()`, `cmd_status()`), `scripts/board.py`
  and `scripts/board.html` (the proposal line and a remote card), `scripts/ci_reading.py` or a
  module beside it for the cache, `scripts/trackers/github.py` (a listing of open pull requests on
  change branches, if `proposal()` alone can't give it), `skills/status/`, `docs/REFERENCE.md`,
  `docs/FEATURES.md`, the tests.
- **Downstream:** the person reading `status` and the board; the status skill, which quotes what
  `status` prints. No agent reads it.
- **Contracts:** the board writes nothing and is in neither `READ_ONLY` nor `ALLOW_RULES`;
  `status` and the board read the `PROPOSALS` record alone, never the tracker (`proposal_said()`,
  AGENTS.md *Landing through a pull request*), which this change loosens to a cached reading and
  must say so where that rule is written; the writes made with no WAIT (AGENTS.md *Updates*, which
  names `CI_CACHE` among them), to which a new cache would be added; core never calls `gh`, only
  the tracker does; a host's name or path in nothing it prints beyond what it prints today.

## Constraints

- Close's record stays what close decides from: nothing here writes `PROPOSALS`, and close never
  reads the new cache in place of its own reading of the pull request.
- A teammate's card is never a change: it enters neither `column()` nor `needs_of()`, and nothing
  counts it as open work of this checkout.
- It should land after 532-pr-landing-hardening, 533-fold-teammate-fixups and
  535-checkout-from-remote, which change what the record holds and what `status` lists for a
  remote branch; whether to name them on `depends_on:` is the person's call.

## Open questions

- ~~Does the board refresh the cached reading itself when it is stale, or only read what `status`
  last cached, so the board still makes no write and no network call?~~ Resolved: it refreshes in
  the background, in memory only, and writes nothing (spec R8–R10).
- ~~How long does a reading serve: `CI_EVERY` (600 s), or its own interval, set in the config?~~
  Resolved: its own constant, `PR_EVERY`, five minutes, with no config key (spec R4).
- ~~Which open pull requests count as a teammate's change: any whose branch is named `NNN-slug` and
  whose head holds a change folder of that name, or only those the tracker labels as the plugin's?~~
  Resolved: any open one into the base, not from a fork, whose branch is a change's name with no
  folder here and no `Close` or `Drop` on the base (spec R12, R13).
- ~~Does `status` show a teammate's pull request on 535's `■ On the remote` line, or in a section of
  its own?~~ Resolved: in 535's `■ On the remote`, one line per branch (spec R14).
