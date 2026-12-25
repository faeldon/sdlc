VERDICT: PASS

- FINDING: `_round_remote()` only asks whether the base branch names `round_check` and `round_remote`. `cmd_check()` goes remote only when `_round_command()` returns scope `round`, and a landing round runs the full `check` locally. A `factory.py check` run by an agent at a landing round would therefore be booked `remote` while it runs the whole local suite. The intent doesn't cover that case. It is unlikely, since builders are the ones who run `check`.

## Notes
- No `checks.md` exists in this change folder, so there are no acceptance checks to read.
- The spec is Tier 1: the intent's Approach is the path I compared against, and it names no end-user command. The closest path is the pool's booking of an agent's command, which the change's own tests exercise.
- The round-1 gate record (`build/round-1.gate.md`) is `GATE: PASS` on both attempts. I did not rerun the gate or the whole suite.

## Evidence
I read the diff. It touches `factory.py`, `machine_pool.py`, the README and two test files.
- **`command_kind(script, remote=False)`** stays pure. It returns `suite` for any `check.sh` without `--remote`, for `factory.py check` when `remote` is false, and for a whole-suite `pytest`. It returns `remote` for `check.sh --remote`, and for `factory.py check` when the flag is set. Everything else is `small`.
- **`cmd_command_run()`** computes the kind without the flag first. Only when that kind is `suite` does it read the base branch's config (`_round_remote()`) and recompute. With no `round_remote`, every command is booked as before.
- **`measured_cores()`** is unchanged in logic: `{size, None}` for `suite` and `{size}` for anything else. So `remote` rows never enter the `suite` measure, and a `remote` command reads only `remote` rows. I confirmed this in the code and in the tests below.
- **Fallback hold:** `cmd_check()` still takes its own `machine_slots(..., "gate", ...)` hold when `_remote_check` returns None, so a fallback is booked at the gate's share while it runs.

I ran only the tests that bear on the findings: `pytest -n 2 tests/test_machine.py tests/test_factory_gate.py -k "remote or kind or measured or fallback"`. That gave **132 passed**. The new tests in that selection cover:
- `command_kind` for remote and suite;
- `measured_cores` keeping `remote` apart;
- a `remote` command booking by its own rows;
- a check's fallback holding the gate's cores.

I did not check the row-writes-`size: remote` test or the README text separately.
