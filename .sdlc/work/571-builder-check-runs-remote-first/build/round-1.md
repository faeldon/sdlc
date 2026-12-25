`factory.py check` now runs `[commands] round_remote` first, wherever a round gate would. When the remote passes, that pass is taken as the round's gate (`Scope: round`), so the whole suite no longer runs on this machine. The new tests and the gate and registry tests pass (184), and I reran each command you named without a pipe. The last full run had one failure; I fixed it and reran its test by name, but didn't run the whole suite again.

## Slices built

1. **The remote runs first and is taken as the round's gate.** A new `_remote_check()`, called from `cmd_check()`, runs `round_remote` through `_held_run()`. It holds one agent slot (`step: remote-gate`), less the share the session already holds, and is told the round's changed paths and fork exactly as `gate` tells them. A pass is recorded as a ledger row with `scope: round`, the remote's command and a `changed` digest of the paths it was told. `take_check()` then writes the attempt with `Scope: round` and a `Changed:` line, as `gate` does.
2. **Fallback or decide.** On a clean exit 75 (tree unchanged), one stderr line says so and `check` runs here exactly as before. Any other exit, or a 75 that changed the tree, decides: its exit is returned and the row is `FAIL`. Every row now has a `scope` key: `full` for a local run, `round` for a remote one.
3. **Stale rule.** `_check_stale()` accepts a `round` row only while its command equals the base branch's `round_remote`, and any other row only while it equals `check`.

With no `round_remote` set, `check` behaves as before; the existing 559 tests still pass, with one change: the row's key set now includes `scope`.

## Tests added (`tests/test_factory_gate.py`)

- `test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate`: one agent slot held, an agent's share of cores, the round's paths passed, nothing run here, taken as a round attempt with the remote's command and digest.
- `test_a_check_whose_remote_says_75_runs_the_check_here`: the fallback runs `check`, and its row is a plain full one.
- `test_a_check_whose_remote_decides_returns_its_exit[red, edits]`: exit 3, and a 75 that edited the tree; nothing runs here and the gate is still owed.
- `test_a_remote_check_is_not_taken_on_a_changed_tree_or_command[tree, remote, check]`: a changed tree or a new `round_remote` voids the pass; a new `check` doesn't.

## Broken runs

- **Remote runs first:** I disabled the remote branch in `cmd_check()`, and `…remote_first…` failed on `'remote-ran' in ''`.
- **One agent slot:** I set kind `gate` in `_remote_check()`, and `…remote_first…` failed: `[('gate','remote-gate',4)] != [('agent','remote-gate',1)]`.
- **Taken as `Scope: round`:** I broke the scope condition in `take_check()`, and `…remote_first…` failed: `('full',…) != ('round',…)`.
- **Clean 75 falls back:** I disabled the fallback return, and `…says_75_runs_the_check_here` failed: `75 == 0`.
- **A tree-changing 75 decides:** I dropped `and not ran["changed"]`, and `…remote_decides…[edits]` failed: `0 == 75`.
- **Stands only on `round_remote`:** I made the stale key `round_check`, and `…not_taken_on_a_changed…` failed on its `why` assertions.

Each edit was put back, and each test passed again.

## Also changed

- **Function order:** the full run's one failure was `test_each_command_sits_beside_its_handler[factory]`, which wants each command's handler directly above it. I moved `_remote_check()` above `cmd_check()`; that test and the gate tests then passed (184).
- **`plan.md`:** written first, then updated to add the `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` edits and the fallback choice.
- **`notes.md`:** one unticked line. A taken remote check's `Changed:` digest was computed before the builder's report existed, so a landing's own path list won't match it, and the landing runs the full `check` instead of `land_rest`. That's safe, and this repo sets no `land_rest`.
- **Docs:** I updated `builder.md`'s paragraph on `check`, two places in the factory README, and two in `docs/REFERENCE.md`. In `docs/CONTRIBUTING.md`, the list of what runs `./check.sh` plainly named `factory.py check`, which in this repo now runs `./check.sh --round --remote` first. The two greps below show every place the docs mention `factory.py check` or `remote-gate`; the rest still hold.

The full run went through the main checkout's `factory.py`, so it ran the old code locally. The new behaviour starts once this change lands.

- DECISION: [default: spec] After a remote exit 75, run the full `[commands] check` here, not `round_check`? Going ahead with `check` unless told otherwise.
  - OPTION: full `check` — keeps a builder's local run what it was, as the Outcome and Approach say ("runs here as today"); a fallback costs the whole suite here
  - OPTION: `round_check` — the same as `gate`'s fallback and lighter; a builder's local full run would no longer be the whole suite
  - WHY: the intent's Outcome and Approach both say the fallback runs as today; the open question was left for this call

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_registry.py tests/test_factory_gate.py
$ uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "not_taken_on_a_changed"
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_gate.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_gate.py
$ git grep -n "factory.py check" -- docs README.md plugins/factory/README.md plugins/factory/agents
$ git grep -n "remote-gate" -- docs plugins/factory/README.md
```
