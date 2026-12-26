DECISION: ESCALATE

**Why:** The build does what the intent asks. Begin now writes an `eject` stop for each change it leaves out, and `needs_of()` words that stop from its problem. Every review round is PASS and the gate is green. No finding is Critical or High, and none is open. D2 narrows the Approach's literal wording, which is a scope call. Because the diff touches the sensitive `train.py`, I can't carry it to the landing with CONFIRM, so the person decides it.

**Open items**
- None. The five nits (F1–F5) are marked minor in `findings.md`.

**Decisions to confirm**
- SETTLED: D1: The intent's Contracts say the `runs/land-step.md` shape is "extended, never redefined". `AFTER_RE` (`[a-z]+`) in `run_records.py` can't read `train --begin`, so `begin` is the only value that keeps the contract. The code review and the security review both checked `BEGIN_AFTER` against that pattern.
- ESCALATED: D2: The Approach says to word the need from the first problem "where the stop names a problem", which covers every stop. The builder narrowed that to begin's stop only, which is a scope call the person should make.
  - OPTION: begin's stop only — no existing board, status or lifecycle test changes, and the Outcome only requires begin's need. Other stops keep the shorter `landing stopped at <step>`.
  - OPTION: every stop that names a problem — matches the Approach's literal wording and makes every need self-explanatory. It makes every need longer and would change about ten existing board, status and lifecycle tests.
  - OPTION: send it back to rebuild as a separate change for the other stops — keeps this change small, at the cost of a second change.
  - WHY: other stops already name a step to fix and rerun, and the board shows their problems. Begin's stop names no step, so only its need has to say why.

**What the person should see at the landing**
- SHOWN: `_close_line` drops the `rebase and ship again` mark whenever the change has a need, so the Landing pointer is not reworded for a begin stop. It disappears. — the intent asked for the pointer to name the way on, and the need carries that instead.
- SHOWN: `_record_land()` takes a new `after` parameter, used only for `stop` and `eject`. A rerun that leaves the change out again rewrites the stop, so the newest reason replaces the first, as the intent recommended. No test runs begin twice (F2). — it fixes the stale `recheck` value the old record would have carried.

**For the person at ship**
- Look first at `plugins/factory/scripts/train.py`: `_record_left_out()` and `_train_begin()`. Then `needs_of()` in `scripts/sdlc.py`, which turns commas into `;` so `status` can join needs.
- Published interface: the `runs/land-step.md` shape. It is extended with `AFTER: begin` and not redefined, as the intent's Contracts name it.

- IMPACT: patch — a change the train leaves out now shows under Needs you with its reason, and nobody holding the previous release has to do anything differently.

- UNDONE: A conflict's reason from `fresh_branch()` already ends `for the person to resolve with /sdlc:ship from its worktree, or sdlc.py resolve`, so begin's problem for a conflict repeats its way on. 580 keeps a conflict in the train, after which only the other refusals reach this text. → dropped: once 580 lands, a conflict stays in the train and no longer reaches begin's text.
- UNDONE: The board's next step for any landing stop reads `fix what it names, then /sdlc-factory:land NNN, or /sdlc:close NNN by hand` (shipped). For begin's stop the close by hand is no way on, as the branch is behind the base. The need itself names the right one. → seed: Board's next step for a begin stop should not offer close by hand
