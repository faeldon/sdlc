VERDICT: PASS

## Notes

I found no Critical or High issues. I looked at the trust boundaries this change touches:

- **Records an agent could write.** The builder has `Write`. The new `runs/fable.md` and `runs/session-start.jsonl` count only when the records ledger vouches for them.
- **The base branch's `[effort]` and `[models]`.** These are read from the base branch alone, as `[models]` already was.
- **The environment a session inherits.** `CLAUDE_CODE_EFFORT_LEVEL` and the person's ultracode setting no longer reach a session.
- **The person-only `fable` command.**
- **Autopilot.** It must never start a Fable session.

### STRIDE on those boundaries

- **Tampering or elevation through an agent-written record.**
  - An agent that writes `FABLE: N` into `runs/fable.md` gets an unvouched file. `fable_recorded()` then returns False, and the builder stays on its configured model.
  - An agent that edits a row of `session-start.jsonl` makes the file unvouched. `session_start()` then returns None, and the resume falls back to `model_for()`'s model with no `--effort`.
  - In both cases the next new session hits `_unvouched_refusal()`, so the forged row is never vouched by a later append.
  - Because the ledger line names the change and the record path, an agent can't borrow a vouched `fable.md` from another change.
  - Rolling a file back to an earlier vouched version only removes rows or rounds, which can only downgrade.
- **A change raising its own effort or putting itself on Fable.** `_effort()` reads `_base_factory(root)` alone. A branch's own `[effort]` only produces the warning, and `test_effort_is_the_base_branchs_and_checked` passes.
- **Unconsented spend under autopilot.** There are three layers:
  - `begin_refusals()` refuses while the base branch's `[models]` names Fable.
  - `cmd_agent` and `cmd_seed_spec` refuse a Fable model under `autopilot_running()`, resumed sessions included.
  - `fable` and `start --model fable` refuse through `fable_refusals()`.

  `cmd_autopilot_agent` is pinned to `AUTOPILOT_MODEL`. `test_autopilot_never_runs_fable` passes.
- **Injection.** Model and effort reach `claude` as argv list items, never through a shell. Effort values are limited to `EFFORT_LEVELS`. A resumed row's values are trusted only when vouched. `fable` takes only an id, so no words of the person's go on a command line.
- **Environment.** `child_env()` drops `CLAUDE_CODE_EFFORT_LEVEL` and sets `CLAUDE_CODE_DISABLE_WORKFLOWS=1`. Host commands get the variable too, which does no harm.

### Medium

**An agent can still record Fable if it strips one environment variable.**
- **What's exposed.** Agents in the landing stage (stage `test`) have Bash. One that runs `env -u SDLC_FACTORY_AGENT_SESSION … factory.py fable NNN` gets past `_agent_refusal()`. `fable_refusals()` refuses only at stage `build`, so the command would write `FABLE: <newest+1>`, vouched.
- **How far it reaches.** The effect is limited. The next restart's `start` then reads the run as chosen, and `run_clauses()` names "the builder on Fable" and what it spends in the question the person answers. That still meets the constraint that no Fable session starts without a question that named it.
- **The cost.** A plain `yes` to that question would run Fable, though the person never picked the `yes, on Fable` option.
- **Where the gap comes from.** This guard is no weaker than the one `tell` and `instruct` already rely on. It is a same-user marker, which AGENTS.md says is no boundary.
- **Fix.** Refuse `fable` unless the change is at a stage where a build question is actually pending, rather than only refusing at `build`. Or have `cmd_fable` require the digest that `start` showed, as `hold` does with `run`. Either way a forged record would need the person's question first.

### Low

- **A landing fix can spend Fable without the landing's question saying so.** `land-fix` and `resolve` resume a builder that started on Fable on Fable again. This follows the resume rule, and the person approved Fable for that session at build. Autopilot refuses it. Consider having `land-check`'s `shown` mention when a builder resume will run on Fable.
- **`costs.jsonl` isn't vouched, so its new fields aren't authoritative.** An agent can forge `model_from` and `effort` there. It is a metrics record and nothing gates a verdict on it, so this is information only. Nothing should ever be gated on those fields.

### Done well

- The design fails safe throughout. A missing or unvouched row downgrades to the configured model and never upgrades.
- The decision to re-vouch the moved seed file in `open-seed` (D1) vouches only text it read while vouched in the seed folder.
- The hold digest now covers `efforts_at` and `fable`, so a stale approving hold asks again rather than starting on Fable.

### Checked and ran

- **Read:** `intent.md`, `spec.md`, `decisions.md`, the gate record (`build/round-1.gate.md`, PASS, scope round), and the full diff of `factory.py`, `autopilot.py`, `holding.py`, `run_state.py`, the build skill and `AGENTS.md`.
- **Helpers inspected:** `_vouch`, `vouched`, `_unvouched_refusal` and `_agent_refusal`.
- **Ran:** `uv run --group dev pytest -q -p no:randomly -n 1` on five tests, which passed with exit 0:
  - `test_autopilot_never_runs_fable`
  - `test_child_env_disables_workflows_and_drops_the_persons_effort`
  - `test_fable_is_recorded_only_by_the_person_and_reaches_only_its_runs_new_builder`
  - `test_a_resumed_session_keeps_its_model_and_effort`
  - `test_effort_is_the_base_branchs_and_checked`
