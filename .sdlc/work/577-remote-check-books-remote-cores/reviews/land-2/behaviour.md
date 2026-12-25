VERDICT: PASS

- FINDING: `_round_remote()` only checks that the base branch names `round_check` and `round_remote`. `cmd_check()` goes remote only when its scope is `round`, and a landing round runs the full `check` locally. An agent's `factory.py check` at a landing round would therefore be booked `remote` while it runs the whole suite. The intent doesn't cover this. It is unlikely, because builders are the ones who run `check`.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The change is Tier 1, and its Approach names no end-user command. I ran the closest path its own tests exercise: how the pool books an agent's command by kind.
- The round gate record, `build/round-1.gate.md`, is `GATE: PASS`. I did not rerun the gate or the whole suite.
- I only read the diff since the rebase. The rebase was clean, and the code is what round 1 reviewed.

## Evidence
I read `git diff e142f00b…HEAD` for `factory.py`, `machine_pool.py`, the README and the two test files.
- **`command_kind(script, remote=False)`** stays pure. A `check.sh` without `--remote` is `suite`. A `check.sh --remote` is `remote`. `factory.py check` is `remote` only when the flag is set, and `suite` otherwise. A whole-suite `pytest` anywhere in the script still makes it `suite`.
- **`cmd_command_run()`** computes the kind without the flag first. It reads the base branch's `round_remote` only when that kind is `suite`. With no `round_remote`, booking is as before.
- **`measured_cores()`** is unchanged in logic. A `suite` reads `suite` rows plus rows with no size. Any other size reads only its own rows. So no `remote` row enters the `suite` measure.
- **The fallback** in `cmd_check()` still takes its own gate hold. The new test pins that the hold declares 12 cores, the gate's share.

I ran `pytest -n 2 tests/test_machine.py tests/test_factory_gate.py -k "remote or kind or measured or fallback"`. It gave 132 passed in 15s. That selection covers:
- `command_kind` for remote and suite;
- `measured_cores` keeping `remote` apart;
- a remote command booking by its fixed weight and writing `size: remote`;
- the fallback hold declaring its cores.
