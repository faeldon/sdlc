I built change 577 and left it uncommitted. I reran the three commands the script couldn't accept, this time without a pipe: 40 passed, 2 passed, and the docs search exited 0. The full `factory.py check 577` passed earlier: its round gate ran on GitHub (run 51794877108), plugin validation ran here, and I edited nothing after it.

`factory.py check` is booked as `remote` only when the base branch names both `round_check` and `round_remote`, not just `round_remote` as the intent's Approach says. The default under Decisions explains why.

## Slices built
1. **`command_kind(script, remote=False)`** (`factory.py`) has a new kind, `remote`:
   - a `check.sh` given `--remote` is `remote`;
   - so is `factory.py check` when the flag is set;
   - a script that also runs a local suite stays `suite`.
2. **`cmd_command_run()`** reads the flag from the base branch through a new `_round_remote()` helper. It does so only when the command would otherwise be a `suite`, so small commands make no extra git call. The hold and the history row both carry the new size.
3. **`measured_cores()`** (`machine_pool.py`) already kept the sizes apart (`suite` reads its own rows and unsized ones, any other size only its own). I only updated its docstring; the test pins the behaviour.
4. **The fallback after a clean exit 75** already runs under its own gate hold. A test now pins that this hold weighs the gate's slots less the session's and declares its cores.
5. **README**, *Per-command slots* and the history passage: both name `remote`.

## Tests, each with its broken run
- **Outcome 1, the kind:** `test_command_kind_reads_a_remote_check` (9 cases).
  - I changed `check.sh` to always return `suite`. It went red (`'suite' == 'remote'`), and so did `test_a_remote_command_books_by_its_own_rows[./check.sh --round --remote…]` (`'fit' != 'weight'`).
  - I made `_round_remote()` return False. `test_a_remote_command_books_by_its_own_rows[./factory.py check 008-True…]` went red (`'fit' != 'weight'`).
- **Outcome 1, the row written:** under the prefix, with the suite's rows already in the history, the same test checks that a remote command is booked by weight and its row says `size: remote`. A `factory.py check` without `round_remote` is still a `suite`, booked by the suite's measure.
- **Outcome 3, the measures kept apart:** `test_measured_cores_keeps_remote_apart`.
  - I let `suite` read `remote` rows: red (`0.1 == 6.0`).
  - I let `remote` read `suite` rows: red, since with fewer than `HISTORY_MIN` rows `6.0 is None` failed. That part also proves a short history books by the fixed weight.
- **Outcome 2, the fallback:** `test_a_checks_fallback_holds_the_gates_cores`. I made the hold's cores `None`: red (`('gate','check',3,None) != (…,12)`).

All code was put back with Edit and the tests rerun green. Named runs: the new tests with 566's kind and size tests (40 passed), the fallback tests (2 passed), then `test_machine.py`, `test_factory_gate.py` and `test_modules.py` together (941 passed).

**`plan.md`:** written before the code. I changed one line afterwards: 566's own test cases were left as they were, not extended. **`notes.md`:** none.

**Docs search:** the only places that restate the kinds were the comment above `COMMAND_ENDS` and the two README passages. All three now name `remote`. The search's one other hit, in `.sdlc/DIRECTION.md`, is unrelated.

The intent's open question, whether 572's remote landing and bisect gates should book by the same `remote` measure, is still open. Those are factory steps rather than agent commands, so this change doesn't reach them.

## Decisions
- DECISION: [default: spec] Book `factory.py check` as `remote` only when the base branch names both `round_check` and `round_remote`, not `round_remote` alone? Going ahead with both unless told otherwise.
  - OPTION: both keys — matches when `cmd_check()` really goes remote (only for a round-scope check, which needs `round_check`); costs one more key read
  - OPTION: `round_remote` alone, as the Approach words it — simpler; a host naming only `round_remote` would book a check that runs here as nearly free
  - WHY: the kind should say where the check actually runs, and without `round_check` it runs here

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_machine.py -k "remote_check or remote_apart or books_by_its_own or command_kind or small_command or by_size" -p no:randomly
$ uv run --group dev pytest -q tests/test_factory_gate.py -k "fallback_holds or remote_says_75" -p no:randomly
$ uv run --group dev ruff check plugins/factory/scripts tests/test_machine.py tests/test_factory_gate.py
$ uv run --group dev ruff format --check plugins/factory/scripts tests
$ uv run --group dev pytest -q tests/test_machine.py tests/test_factory_gate.py tests/test_modules.py -n 4
$ git grep -n -E "\`suite\` and a \`small\`|\"small\"|suite.*small|small.*suite" -- docs README.md plugins/factory/README.md plugins/factory/scripts scripts .sdlc/*.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 577
```
