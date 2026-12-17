---
id: 431
slug: harness-snapshot-and-built-ins-evaluated-before-adopted
tier: 2
impact: minor
stage: shipped
created: 2026-12-17
opened: 2026-12-17T15:02Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-07-13
depends_on:
serves: [O4, O5]
origin: self
---

# 431 — The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it

## Problem

Claude Code keeps adding built-ins that overlap what sdlc builds itself: `/code-review` with
parallel and cloud reviewers and `/security-review` (beside ship's `sdlc:reviewer` and
`sdlc:security` and the factory's reviewers), `/simplify`, the `Workflow` tool (beside the
factory's own orchestration), worktree isolation (beside sdlc's worktrees), `/ship` and `/steward`
(beside ship, close and the landing train), scheduled agents (beside autopilot's loop) and Artifacts
(beside the board). Their availability varies by plan (Pro and Max against Team and Enterprise),
admin policy, region, API provider (Anthropic, Bedrock, Vertex) and cloud access. Nothing in the
plugin notices a new built-in, and nothing records what a given install offers, so sdlc keeps
maintaining what Claude Code may already do better or cheaper, and has no way to tell where a
built-in is present and where it isn't (2026-12-07-13).

The retrospective already records which Claude Code version each change ran under (`Sdlc-Runtime`,
`underneath()` in `scripts/retro.py`), so it can tell when the version moved, but not what that move
brought.

## Outcome

- A read-only `sdlc.py harness` records what this install offers: `claude --version`, its commands
  and flags, the enabled plugins, and, through one small paid `claude -p` probe kept out of the
  gate and run only when the person asks, the built-in skills and tools a session gets. It writes
  `.sdlc/reports/harness-<date>.json`, never committed, holding no host's name or path and no
  connector or account details beyond the names of built-ins.
- The retrospective reads the newest snapshot against the one before it and lists the built-ins
  that appeared, disappeared or changed, `unmeasured` when no snapshot exists.
- For each built-in that overlaps a feature in `docs/FEATURES.md`, the retrospective proposes one
  seed, "evaluate <built-in> against <our feature>", never a swap.
- `guide/process.md` states the stance once: an overlap is evaluated as an ordinary change that
  baselines both on the same inputs for cost (tokens and dollars, from the figures the factory
  already records), behaviour (whether it fits what sdlc's agents and skills rely on: evidence,
  verdict and decision lines, worktrees) and availability; then adopt when the built-in passes and
  is available wherever hosts run (ours removed, the minimum Claude Code version pinned), wrap when
  it passes but availability varies (the built-in where the install's snapshot shows it present,
  ours as the fallback, chosen by presence and never by guessing plan or region, with both paths
  tested), or keep ours when it doesn't earn the switch; and the retrospective revisits each wrap,
  turning it into an adopt once every host's snapshot shows the built-in.
- Tests cover the snapshot's shape with a stand-in `claude`, the diff between two snapshots, the
  proposal of an evaluate seed for an overlap and none for a non-overlap, and that the gate never
  runs the paid probe.
- `./check.sh` passes, and `sdlc.py drift` reports nothing here.
- **Moves O4:** the retrospective's direction weighs what Claude Code now offers, from a record of
  this install.
- **Moves O5:** sdlc can retire what a built-in covers, once measured.

## Affected

- **Area:** a new read-only command, the retrospective, the process guide.
- **Files & components:** `scripts/sdlc.py` (`harness`, `COMMANDS`, `READ_ONLY` only if it reaches
  no network and runs no paid probe by default), `scripts/retro.py`, `skills/retro/SKILL.md`,
  `guide/process.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`, `.sdlc/setup.json`, tests.
- **Downstream:** every host that runs a retrospective; future evaluate changes.
- **Contracts:** nothing local names a host or a machine; the retrospective is read-only but for
  its report and marks what no record shows `unmeasured`; no paid run in `check.sh` or CI; a command
  that reaches the network or costs money is never in `READ_ONLY` or `ALLOW_RULES`; a change that
  edits `guide/` reruns `sdlc.py record`.

## Constraints

- The paid probe runs only on the person's ask, never from the retrospective on its own.
- No snapshot is committed: each holds what one install offers.

## Open questions

- ~~Does `harness` run the paid probe only with a flag (`--probe`), or ask first when run bare?~~
  Resolved: only with `--probe`; a bare run never probes (spec R3).
- ~~Where does `docs/FEATURES.md` mark which sdlc feature a built-in overlaps, so the match is a
  lookup and not a judgement?~~ Resolved: an `Overlaps:` clause on the feature's own entry, read
  by one parser, `overlap_markers()` (spec R12).
