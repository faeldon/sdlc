---
id: 257
slug: answer-round-reviews-delta
tier: 2
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T08:23Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-15
depends_on:
serves: [O5]
origin: host
opened_by: autopilot
---

# 257 — A round after a person's answer reviews what the answer changed

## Problem

A person's answer that departs from a default costs a whole review round. When a person ticks a line in `decisions.md`, `factory.py agent --task decided` resumes the builder with the answer. The builder writes the next round's report (`build/round-<R+1>.md`). A restart does the same with the person's words (`R<k> (person, restart)`, read by `read_restart_words()`). That round then shows as unreviewed. `loop_state()` in `plugins/factory/scripts/run_state.py` sets `missing` to the run's whole reviewer list (`list(run["reviewers"])`), at whatever depth `depth()` chose for the diff as a whole.

So a round whose only new work is one decided answer reruns every reviewer, at full depth, on the whole change. That includes security, even when the answer changed nothing near a sensitive or trust-boundary path. The reviewers aren't told that the answer was the round's only cause, or which paths it changed. A rework round already gets this: the review prompt's `reworked` part names the paths changed since the round before (`reworked()`, from the `build/round-<N>.files` snapshots). A decided round or a restart round doesn't get that narrowing.

This is the factory's counterpart of change 251 (ship's re-review after fixes reads the fixes). It comes close to two stated rules:
- `verdicts` decides from the rounds alone, so which reviewers a round needs must come from the round files and the ledger, never from an agent's judgement.
- `depth()`'s "a run never lightens" applies to the run's depth. This change narrows a single round. It doesn't make the run lighter.

## Outcome

- Some rounds have no new work but one decided answer (a `decided` step) or a restart's words. For such a round, `verdicts` lists as `missing` only the reviewers the round's changed paths call for, not the run's full list.
- Security is among those reviewers only when the round's delta touches a `[review] sensitive` path, matched by `risk_paths()`, or a trust-boundary path.
- Each reviewer of such a round is told:
  - the answer (the ledger line's id and its words, or the restart's words);
  - the paths changed since the last reviewed round;
  - that its review covers what the answer changed.
- Full depth, with every reviewer on the whole change, returns when the delta needs it. The spec names when: for example a sensitive hit, a delta past a size, or a reviewer's kept change still open.
- A round that holds other new work besides the answer reviews as it does today.
- `verdicts`' output says why a round ran narrowed, the same way `depth()` reports its `why`.
- Tests cover each case:
  - a decided round with a narrow delta gets the narrowed reviewer list and the delta prompt;
  - a delta touching a sensitive path brings security back;
  - a round with other new work keeps the full list.

## Affected

- **Area:** the factory's build loop. Its reviewer dispatch and its review prompts.
- **Files & components:**
  - `plugins/factory/scripts/run_state.py`: `loop_state()`'s `missing` for an unreviewed round, and `reworked()` or a sibling for the delta;
  - `plugins/factory/scripts/factory.py`: `depth()` or a helper beside it, the `review` task in `_task_prompt()`, and `cmd_verdicts`' output;
  - the factory's review prompt parts (a part beside `reworked` and `upgraded`);
  - `plugins/factory/agents/` reviewer prompts, if they must read the new part;
  - the factory README's round and depth descriptions;
  - tests for `verdicts` and `agent`.
- **Downstream:** every factory run and autopilot run in which a person answers a decision, or a restart carries words. The board and `status` read `verdicts`' state through `scripts/factory_records.py`. If a new field must be read there, its copy is pinned by `tests/test_modules.py`.
- **Contracts:**
  - `verdicts` decides from the rounds alone (`run_state.py`'s docstring).
  - The depth never lightens across a run.
  - `[review] sensitive` is matched by the script (`risk_paths()`), never judged by an agent.
  - Agents that judge have no Write.
  - No agent but the builder runs `checks.md`.

## Constraints

- Which reviewers run is decided by the script from the round files, the snapshots and `decisions.md`. A reviewer or the builder never decides it.
- A round never escapes a reviewer its delta's paths call for. If there is doubt (a missing snapshot, an unreadable ledger line), the full list runs, the same way `reworked()` returns None so that the reviewers read everything.
- The run's depth (`depth()`'s `full`/`light`) and its round count are unchanged. Only one round's reviewer list and prompt narrow.
- Change 250 edits the rework/exhausted rule in the same `loop_state()`, and the `UNTESTABLE`/`PERSON` lines. This change leaves those alone and touches only the unreviewed-round dispatch.
- The cost figures and records a round already writes keep their shape. This change only extends them.

## Open questions

- How does the script tell that a round's only new work was a decided answer? Candidates: the round report written by `--task decided` (marked, or matched against `runs/` records), the ledger line ticked since the last reviewed round, or the restart record's `WORDS:` id.
- Which reviewers does a delta "call for"? One option is a fixed map from path kinds to roles: tests→test, docs→docs, UI paths→ui/ux, a sensitive hit→security. Another is the reviewers who reviewed those paths last round. Which reviewers always run (code? behaviour?) whatever the delta?
- What counts as a trust-boundary path beyond `[review] sensitive`? Is it a new config key, or `sensitive` alone?
- When does full depth return? A sensitive hit, a delta over some size, an open kept change from the last round, or the approver's escalation reasons on a restart?
- Is a restart's round (a fresh builder after an ESCALATE) really "only the answer's" work? Or does a restart, which rebuilds, always review in full, with only the decided step narrowed?
