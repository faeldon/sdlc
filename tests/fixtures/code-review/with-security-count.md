10 findings (1 security):

1. `plugins/factory/scripts/autopilot.py:1055`: The wave and train workers can copy `state` while the main loop is changing it. The lambdas at lines 1055 and 1059 call `state_copy(state)` inside the worker thread, not when the work is submitted. Meanwhile `run_loop` keeps running `apply_change`/`apply_wave` and `write_state` on the same dict. Fix: take the copy at submit time, e.g. `lambda s=state_copy(state): open_wave(main, s, items, room)`.

   Failure scenario: A change step finishes just as the wave worker starts. The main thread runs `apply_change`, which appends to `state['calls']` and updates `mine`, while the worker is inside `json.dumps(state)`. This raises `RuntimeError: dictionary changed size during iteration`. `fut.result()` then re-raises it in the main loop, so the whole autopilot run crashes with no summary written.

2. `plugins/factory/scripts/autopilot.py:365`: The dollar cap stops counting a change's cost once that change lands. `run_usd` adds a change's `runs/costs.jsonl` only while its folder still exists in its worktree. Close removes both the worktree and the folder. Fix: keep each change's spend in the state (or in the run folder) before landing, and add the landed changes' frozen cost to the total.

   Failure scenario: With `--usd 20`, a change that cost $15 lands and closes, so its worktree is removed. `run_usd` now reports about $0 for it, `hard_stops` sees room under the cap, and the run opens and builds more seeds. It ends up spending well past $20.

3. Security `plugins/factory/scripts/factory.py:3465`: The `--by autopilot` guard is easy to fake. `autopilot_running` only checks that the env var names the lock path and that some process holds the lock. That path is fixed and known (git common dir + `sdlc-factory-autopilot-run.lock`). Any agent session with Bash can set the env var itself while a run is live, even though `agent_env()` strips it. Fix: use a secret per run, e.g. a random token in the lock file or state that only `_env()` passes to children, and compare it.

   Failure scenario: During an autopilot run, a builder agent runs `SDLC_FACTORY_AUTOPILOT_RUN=$(git rev-parse --git-common-dir)/sdlc-factory-autopilot-run.lock python factory.py answer 042 D3 --by autopilot`, or `write-spec --by autopilot`, or `land --by autopilot`. The call is accepted and recorded as autopilot's, which breaks R2.

4. `plugins/factory/scripts/autopilot.py:1270`: A run that crashed or was killed cannot be abandoned. `--begin` refuses with the advice `--cancel ends it`. But `--cancel` (line 1297) refuses with 'no autopilot --run is under way' whenever no process holds the lock, which is always the case after a crash. Fix: let `--cancel` with no live lock mark the state ended (set `ended`, write the summary).

   Failure scenario: `autopilot --run` is killed (laptop sleeps, SIGKILL), leaving a state with no `ended`. The person runs `--begin` and is told to use `--cancel`. `--cancel` refuses. The only way forward is `--run`, which resumes the old run's changes against their will.

5. `scripts/factory_records.py:392`: On board cards, a look that autopilot answered shows as not filed and not cleared. The look branch strips only `DECIDED` (` → decided: `), so for an autopilot line `words` keeps ` → decided by autopilot: seen`. That text never matches `looked`, so the line is skipped as history. Fix: partition on `DECIDED_AUTOPILOT` first, as `read_ledger` now does.

   Failure scenario: The approver escalates with a look reason. `answer --by autopilot` ticks it as `- [x] D4 (approver round 2, look): X → decided by autopilot: seen`. `card_reading` then reports the reason with `filed: False, cleared: False`, so the card shows an un-filed, uncleared look on a change that was in fact answered.

6. `plugins/factory/scripts/landing.py:434`: The landing commit records autopilot's answers as if the person decided them. `escalation_lines` writes `D2: decided: <answer>` for every decided line, and `read_ledger` now marks autopilot-answered lines as `decided` too. The `decided_by` field is ignored here. Fix: when `d['decided_by'] == 'autopilot'`, write e.g. `D2: decided by autopilot: <answer>`.

   Failure scenario: An ESCALATE change lands with by=autopilot after autopilot answered blocking D2 and look D4. The commit body says `D2: decided: use option A` and `D4: acknowledged: seen`, the same words a person's answer gets. This contradicts R5 ('never the person's word').

7. `plugins/factory/scripts/landing.py:1250`: `land --by autopilot` can write the person's confirmation on a default. `cmd_land` now sends `autopilot` through `_dispose` the same way as `person`. `_dispose` ticks every still-open default with `DECIDED + CONFIRMED`, the person's own mark, not `DECIDED_AUTOPILOT`. Fix: when `by == 'autopilot'`, write `DECIDED_AUTOPILOT` (or refuse if any default is still assumed).

   Failure scenario: A default is raised after `finish()` answered the ledger, e.g. during a landing fix or resolve. The train then runs `land --by autopilot`. The default becomes `→ decided: confirmed`, and `autonomy_counts` counts it as a person's `confirmed` default, not autopilot's.

8. `plugins/factory/scripts/landing.py:2065`: A train begun `--by autopilot` cannot be finished by the person. The train state keeps `by: autopilot`, and every later `land --by autopilot` step is refused by `by_refusal` unless a live autopilot run's lock and marker exist. Fix: when no autopilot run is live, have the train stop with a clear way on (e.g. 'train --stop'), or let the person take it over as `person`.

   Failure scenario: Autopilot crashes or is cancelled mid-train. The person runs `factory.py train` to resume it. The land step fails with '--by autopilot is autopilot's alone…', and the train can only be stopped, putting every change back.

9. `plugins/factory/scripts/autopilot.py:864`: `land_batch` never checks whether `train --run` itself failed. If `ran` exits non-zero with refusals but no `stopped` key, nothing is landed, nothing is held, and the batch stays `ready` with the train possibly still begun. Fix: check `_failed(ran)` when there is no `stopped`, then hold the batch and run `train --stop`.

   Failure scenario: `train --run` returns `{refusals: [RUN_UNDER_WAY]}` or crashes. The changes stay `ready`. On the next loop `train --begin` is refused ('a train is under way'), and only then are they held with a misleading reason. A train state that was begun is left behind.

10. `plugins/factory/skills/autopilot/SKILL.md:124`: The skill starts `autopilot --run` with the Bash tool's `run_in_background` but sets no `timeout`. A background command is stopped after 10 minutes by default, and after 2 hours at most. A run bounded by `--hours` is therefore killed partway, usually mid-step. Fix: run the loop detached from the session (e.g. `nohup`/`setsid`, then poll with `--summary`), or at least pass the largest timeout and cap `--hours` below it.

    Failure scenario: The person approves `--usd 30 --hours 6`. The skill starts `autopilot --run` in the background with the default timeout. After 10 minutes the harness kills the process, possibly mid-train or mid-`sdlc new`. The state is left un-ended and can't be cancelled (see the `--cancel` finding), and a half-begun train may be left behind.