---
id: 565
slug: remote-round-gate
tier: 2
impact: none
stage: shipped
created: 2026-12-25
opened: 2026-12-25T03:22Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-8
depends_on:
serves: [O3]
origin: self
---

# 565 — Run the build-round gate on GitHub Actions, off this machine

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

This repo's factory build-round gate, `[commands] round_check` (`./check.sh --round`), runs on the
author's machine, where it competes with the builders and reviewers for the machine pool's slots.
Seen 2026-12-25 across the open worktrees: 13 round gates ran a median 9.4 min (6.1–13.1) and
first waited a median 8.2 min for slots, 50 min at worst, so a round's verdict took about 17 min
from asking. Five landing gates, which run at the `land` level, ran 7.1 min and never waited. A
gate holds 3/4 of the pool, so while one runs the agents beside it wait too: 554's builder had
commands refused after waiting 5 minutes each.

A pilot the same day showed the gate runs well elsewhere: `main`'s tree, pushed as a throwaway
commit to the private gate mirror under `refs/gates/pilot-1` and split by test
file across 4 standard GitHub Actions runners, passed in 5 min 25 s from dispatch to verdict
(each runner started within 10–22 s, set up in 20–35 s, and ran its share in 186–281 s; 8,311
passed), for about 20 runner-minutes, about $0.12. The first push of the scratch commit was
refused once and went through on a retry.

## Outcome

`round_check` is `./check.sh --round --remote`. A factory round's gate builds a throwaway commit
of the worktree as it stands, pushes it to the private gate mirror, runs the round's lint, format
check and `pytest --round` there across shards, prints the failures a red run found, removes the
ref, then runs the two `claude plugin validate --strict` steps locally, and exits as the local gate
would. No branch, index or `HEAD` moves, and the tree is left as it was, so the factory's verdict
(exit code and unchanged tree) reads it as it reads today's gate. When the remote can't run (no
mirror configured, `gh` not signed in, the push or dispatch refused, the run never reaching its
tests, as when the org's minutes run out), it says why and runs the local `--round` gate instead,
so an infrastructure fault never reads as a red build. The landing's `check`, `land_rest` and the
bisect gate stay local, so everything that lands is still gated on this machine. A round gate's
verdict comes in about 5–7 min, with none of this machine's slots or memory spent on its tests,
and the measured fit lowers the round gate's local weight once its runs show it.

## Adds or removes

Adds a mode to this repo's own `check.sh`, a helper beside it, a `gate.yml` workflow that only
runs on dispatch, a per-clone setting naming the mirror, and the docs that say how this repo's
gate runs. It adds nothing to the plugin: the factory runs a host's `round_check` as it always
has, and a host that wants this writes its own command. Removing something instead would not do:
the round gate's cost is its tests' CPU on this machine, which only running them elsewhere frees.
It is a prescription only in this repo's own tooling, and the push it makes is one no question
stands behind, which the spec must justify (Open questions).

## Affected

- **Area:** this repo's own gate tooling and its contributor docs; no plugin code.
- **Files & components:** `check.sh`, a new remote-gate helper (beside `tests/round_gate.py`, or
  as the spec places it), `.github/workflows/gate.yml`, `.sdlc/config.toml` (`round_check`),
  `docs/CONTRIBUTING.md` (*The gate*), tests for the helper, and `tests/test_ci.py`'s pinning of
  every action by commit, which the new workflow must meet.
- **Downstream:** every factory build round in this repo; a contributor without the mirror, whose
  round gate falls back to local; the private gate mirror, created and empty but
  for a stub workflow on its `main`.
- **Contracts:** *Only the named steps push* (the plugin's pushes; this push is the host's own
  command, not the plugin's, but the spec says why it needs no question); *Nothing public names
  the agent* and the rule that run records never reach a public repo (the scratch commit carries
  the change's uncommitted folder, so it goes only to the private mirror, never to `origin`); the
  gate's verdict being its exit code and an unchanged tree (`factory.py` `_gate_step()`); *The
  scripts run on Windows* for any Python helper; `tests/test_nothing_local.py` (no home paths in
  the helper or the docs).

## Constraints

- The scratch commit is built with a temporary index outside the tree and `git commit-tree`, and
  is pushed only to the configured mirror under `refs/gates/`, never to `origin` or a branch.
- A timed-out or killed gate cancels its remote run and removes its ref.
- A refused push is retried once before falling back.
- Nothing but `--remote` changes what `./check.sh`, `--round` or `--rest` do today.
- `check`, `land_rest` and the bisect gate are not made remote.
- The workflow's token only reads (`permissions: contents: read`), it gets no secrets, and each
  action is pinned by commit.

## Open questions

- ~~Where is the mirror named: a per-clone `git config` key, an environment variable, or a gitignored file? It must not be a committed setting a contributor without access would trip on.~~ Resolved: the clone's `git config gate.mirror`, per clone and never committed; unset falls back to the local gate (spec R3).
- ~~The push no question stands behind: is a scratch ref on a private mirror, removed after its run, state like the gate's own records rather than a publish, and what does the spec say to bound it?~~ Resolved: state, not a publish, bounded to the configured private mirror, `refs/gates/<login>/` only, removed after each run and swept when stale (spec R3, R5, R15, Contracts touched).
- ~~How are the tests split: by file size (the pilot, 186–281 s across shards) or by measured durations, and is 4 shards the default?~~ Resolved: greedy by file size over 4 fixed shards, the round's left-out files weighing nothing; measured durations later (spec R9).
- ~~How does a red run's output reach the builder: which of the run's logs are printed, so the gate record's 80-line tail names the failing tests as a local gate's does?~~ Resolved: the failed gate steps' logs, cleaned, then a summary of at most 60 lines ending on the run's id (spec R12).
- ~~How does the mirror's `main` keep a dispatchable copy of `gate.yml` while each run uses the one in the scratch commit?~~ Resolved: `main` keeps a thin copy updated by a documented step; a copy that differs from the tree's falls back (spec R7, R19).
- ~~`SDLC_CHANGED`, which `--round` reads: passed as a dispatch input, or another way, within the input's size limit?~~ Resolved: dispatch inputs `changed`, cut to `TRIGGERS` paths, and `changed_set` (spec R8).
