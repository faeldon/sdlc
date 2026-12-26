---
id: 607
slug: piped-runs-count-as-evidence
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T05:41Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-16
depends_on:
serves: [O6, O5]
origin: self
---

# 607 — A builder's piped test runs count as evidence, so its report needs no mend

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Builders run their tests through `| tail` or `| grep` while they work, then cite those runs in
their report's `## Evidence`. The evidence check (`plugins/factory/scripts/evidence.py`) rightly
refuses them (`CITED_PART_RUN`): behind a pipe the call's exit is the last stage's, so a failed
`pytest … | tail` reads as green. Each refusal costs a mend turn, a paid session. 582 told the
builder to cite only unpiped runs (`plugins/factory/agents/builder.md`), yet four of the six builds
started on 2026-12-26 still needed the mend (581, 586, 587, 588), 588 among them though its base
already held 582's rule; 581's round-1 mend listed 11 such commands. More prompt prose has not fixed
it. Every host that runs the factory pays the same: its builder pipes its own tests (`npm test |
tail`, `cargo test 2>&1 | grep`) for the same reason.

- **Moves O6:** a builder's report is judged on what really ran, without a mend round between it
  and its reviewers.
- **Moves O5:** fewer paid mend sessions, in this repo and every host's factory.

## Outcome

- A builder's piped run of a command (`pytest … | tail -20`) counts as evidence for that command
  when the record shows that command's own exit, and is judged by it: a red `pytest` behind a
  green `tail` is red.
- No command an agent runs behaves differently: no shell option is turned on for it.
- What has no exit of its own still stays refused as now: a command chained with `;`, a background
  run, and a part of a call the script can't split.
- The evidence record keeps what the judge reads, so the judgement stays reproducible from the
  committed record alone.
- Tests drive a piped green, a piped red behind a green last stage, and a run with no stage exits
  (the fallback hold, or an older record) through the judge.
- `./check.sh` passes.

## Adds or removes

Adds the pipe stages' exits to what the evidence record keeps, and a reading of them to the judge.
Removing something would not do it: the refusal is right while the exit isn't known, and the prompt
rule (582) is already there and isn't followed. If the mechanism lands, 582's prompt line and the
refusal's `set -o pipefail` allowance may be loosened; the spec says which.

## Affected

- **Area:** the factory's evidence check and the agent's command runner.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`session_calls()`,
  `evidence_record()`, `_part_exit()`, `CITED_PART_RUN`), `plugins/factory/scripts/factory.py`
  (`command-run`, `command_prefix()`, `_agent_shell()`), `plugins/factory/agents/builder.md`, the
  factory README's evidence section, their tests.
- **Downstream:** every factory builder and resolver report, in every host.
- **Contracts:** the evidence record is committed and vouched for, never edited; its format is read
  by the judge alone; a record written before this change still judges as it did. Agents' commands
  run as written (`_agent_shell()` in the Bash tool's bash or zsh); Windows' PowerShell calls
  (`SHELL_TOOLS`) are left as they are.

## Constraints

- No `pipefail` or other shell option turned on in an agent's shell: it changes what every piped
  command reports, host commands included, and some ordinary pipes then fail falsely
  (`cmd | head -1`, where the producer dies of SIGPIPE when `head` exits early; a pipe cut short by
  `grep -q`; `yes | installer`).
- Only the pipe gets a mechanical answer; `;` and background runs stay refused.

## Open questions

- ~~Where do the stage exits come from?~~ Resolved: `command-run` captures the final pipeline's stage exits into a per-session stage file; a fallback session records none (spec R1, R4, R8).
- ~~Which stage does a citation name?~~ Resolved: a citation of one stage by that stage's exit; one spanning stages, the whole pipe included, by its first (spec R7).
- ~~Does 582's prompt line stay?~~ Resolved: kept, reworded in builder.md and resolver.md (spec R10).
