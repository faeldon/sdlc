Change 454 is built and uncommitted, with HEAD unchanged at `05256d36`. All 15 requirements have tests or acceptance checks, and the named tests and ruff pass (cited below). I also ran the full gate through `factory.py check 454`. Its first run had four failures, which I fixed (below). The rerun ended with plugin validation passing, but I piped both runs through `tail`, so I cite neither; the script's own gate is the record.

**Slices built**
1. **Effort config (R1, R2).** New `[effort]` table, read only from the base branch, with validation and the same "read from the base branch" warning `[models]` gives. Defaults: `high` for the spec-writer, the security reviewer, `sensitive-builder` and `fable`; `medium` for everything else; never `max`.
2. **`effort_for()` (R3).** A Tier 2 builder gets `sensitive-builder` when its diff, or a tracked path its intent or spec names (directories expanded), is on the base branch's `[review] sensitive` list.
3. **Every session (R4–R6).**
   - `cmd_agent` (which includes the train's resolver), `cmd_seed_spec` and `cmd_autopilot_agent` all pass `--effort`; a key set to `default` passes no flag.
   - Each new session writes a vouched row to `runs/session-start.jsonl`; a `--resume` passes that row's model and effort.
   - Each `costs.jsonl` row gains `effort` and `model_from`.
4. **`child_env()` (R7).** Sets `CLAUDE_CODE_DISABLE_WORKFLOWS=1` and drops `CLAUDE_CODE_EFFORT_LEVEL`.
5. **Fable (R8, R11).**
   - `start --for build --model fable` gives a `fable` object, plus `models_at` and `efforts_at` with the builder on Fable at both depths; it refuses under autopilot, for `--for spec`, and when the next builder session would be resumed. The seed form takes the flag the same way.
   - New person-only `factory.py fable NNN` appends a vouched `FABLE: <round>`; only that run's new builder sessions read it.
6. **Question and preview (R9, R10).**
   - The `Models` lines now read `builder opus medium`. A run with any role on Fable gets a question clause naming the role and what Fable spends, and a `Fable:` line in the preview.
   - A restart's question offers `yes, on Fable`. It is first and recommended, with reasons, for: `## Reconsider the approach`, rounds run out (`ran_out`, new in `loop_state()`), a stuck or untestable stop, or a second restart. Otherwise it comes second with no recommendation.
7. **Hold digest (R12).** `RUN_KEYS` gains `efforts_at` and `fable`, and `_run_fields()` now takes the folder.
8. **Autopilot (R13).** `begin_refusals()` refuses while the base branch's `[models]` names Fable; `agent` refuses a Fable session under autopilot.
9. **Skill and docs (R14, R15).** The build skill (argument-hint, Steps 0, 2 and 3, the new `fable *` rule), the README, AGENTS.md and `checks.md`.

**Tests added:** every test the spec names, in the files it names. R4's test lives in `tests/test_factory_agent.py` and covers `agent`'s own sessions; the resolver, seed spec-writer and autopilot sessions are pinned in their own files' setups (`test_train.py`, `test_factory_seed.py`, a new `test_autopilots_sessions_get_their_effort`). Two extra tests: a restart's own Fable round, and the seed form's `--model fable`. I updated existing tests that pinned the old shape: the cost row, the `Models` preview line, the restart question text, `cli_start`'s arguments and the config defaults. Red-first was seen for R1, R2, R3, R7, R8, R9 and R10, R11 and R13. R4–R6's tests went in after the code. R12's test passed on its first run because its code went in with R8.

**Gate failures fixed:** the first full run had four reds. Two were a session refused when there is no git common dir or the ledger is locked, which led to the best-effort row below. The other two were the config-defaults test and an AGENTS.md line over 100 columns.

**Departures from the spec's Design, all written into plan.md:**
- A writer refuses to append to an unvouched `session-start.jsonl` or `fable.md` (the existing `_unvouched_refusal()` rule). Otherwise vouching the whole file at each append would vouch an agent's earlier edit.
- `open-seed` re-vouches the moved start record under the change's name. The spec said it would simply stop vouching, but then the rule above would refuse the change's first new session (D below).
- A start row the ledger can't take is skipped, not a stop. That session's resume then falls back to R5's no-row case.
- Autopilot's sessions write start rows too.
- Neither new record is in `RECORD_GLOBS`, so the landing code is unchanged, as the spec asks.

`notes.md`: nothing added.

- DECISION: [default: spec] Re-vouch a seed's moved `runs/session-start.jsonl` under the change's name in `open-seed`, rather than leave it unvouched as the Design says? Going ahead with re-vouching unless told otherwise.
  - OPTION: re-vouch when it was vouched in the seed folder — the change's first new session can append; no seed row was ever an agent's to edit
  - OPTION: leave it unvouched, as the spec's Design says — with no-append-to-unvouched, a Tier 2 seed's first builder session is refused until the person deletes the file
  - OPTION: drop the file at `open-seed` — no refusal, but the change loses the seed spec-writer's start record
  - WHY: the spec's own R5 hole (whole-file vouching re-vouches an edit) needs the refusal, and the refusal needs this
- UNTESTABLE: none

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/454-factory-effort-by-rule-and-fable-on-the-persons-word && uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py tests/test_autopilot.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_factory_loop.py tests/test_evidence_record.py tests/test_feature_map.py -k "effort or fable or cost_row or resumed_session or records_its_figures or child_env or previews_the_run or escalated_change_back or routes_a_seed or seed_spec_runs or landing_fix_resumes or resolver_with_every_change or config_defaults_and_its_warnings or failed_record_files_the_reply or agents_md_fits or run_fields or round_check_on_the_base or begin_refusals"
$ cd <path-to-clone>/.claude/worktrees/454-factory-effort-by-rule-and-fable-on-the-persons-word && uv run --group dev pytest -q -p no:randomly "tests/test_machine.py::test_command_slots_fall_back_to_the_whole_session_hold" tests/test_skills.py tests/test_modules.py
$ cd <path-to-clone>/.claude/worktrees/454-factory-effort-by-rule-and-fable-on-the-persons-word && uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ cd <path-to-clone>/.claude/worktrees/454-factory-effort-by-rule-and-fable-on-the-persons-word && f=plugins/factory/skills/build/SKILL.md && grep -q '^argument-hint: .*--model fable' "$f" && grep -qF "'Bash(uv run --quiet --script \"\${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py fable *)'" "$f" && grep -qF 'factory.py start <NNN> --for build --model fable' "$f" && grep -qF 'factory.py fable <NNN>' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'record it first, before `restart`, `write-spec`, `stage` or `hold`' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never read `on Fable` as direction words' && grep -qF 'yes, on Fable' "$f"
$ cd <path-to-clone>/.claude/worktrees/454-factory-effort-by-rule-and-fable-on-the-persons-word && r=plugins/factory/README.md && grep -qF '[effort]' "$r" && grep -qF 'sensitive-builder' "$r" && grep -qF 'runs/session-start.jsonl' "$r" && grep -qF 'runs/fable.md' "$r" && grep -qF 'CLAUDE_CODE_DISABLE_WORKFLOWS=1' "$r" && grep -qF -- '--model fable' "$r" && grep -qF 'yes, on Fable' "$r" && grep -qF 'factory.py fable NNN' "$r" && tr -s '[:space:]' ' ' < "$r" | grep -qF 'then on usage credits, which a headless session spends without asking' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'reasks an agent, starts a session on Fable,'
```
