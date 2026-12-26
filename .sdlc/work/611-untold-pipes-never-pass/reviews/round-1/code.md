VERDICT: PASS

I found no Critical or Required issues. I didn't run any tests myself, so what follows rests on reading the diff and the gate's record.

- **Gate:** `build/round-1.gate.md` is `GATE: PASS` with exit 0 on the round check. Its output ends in `✔ Validation passed` for the plugin check.
- **R1 and R2:** `_expected_run()` now stops at the latest call that ran the citation. A form whose exit is told still wins inside that call. A later green told run still clears an earlier red or untold one.
- **R3:** `_run_in()` marks a row that spans a `|` before the final pipeline as untold and piped. That covers a row with no pipefail, whether or not the call has stage exits. A citation that is the whole call returns before the row loop, as the spec says.
- **R4:** `_capture_for()` calls `tool_command()` only after `staged_script()` has added a capture. `staged_script()` already catches `ValueError` from `_tool_parts()`, so the call can't raise.
- **R5:** `command-run` writes one line per captured run. A `finally` copies a one-line scratch file of the right key into the stage file, or writes the key alone. It removes the scratch file either way. `_claude()` also removes any scratch file left beside the stage file.
- **R6 and R7:** `staged_calls()` pairs lines to runs by position. It drops harness-refused and hook-refused calls from the runs, and gives no key any stages when the line count differs or a run has no exit.
- **R8:** `READING_RE` is stricter in what it matches. The `set` and `shopt` patterns stop at `;`, `&`, `|` and a newline.
- **R9:** the three phrases the docstring check greps for are gone from `evidence.py`. I ran that grep myself and it matched nothing. The module docstring and the touched function docstrings state the new rules.
- **D1:** the builder's open decision is only informational. Errexit stopping a run before its capture happens only under bash 3.2. Other shells record the true exits, and the key-alone path covers `exit` and busy refusals everywhere.

## Notes
- Done well: one line per run, written only by `command-run`'s own Python, makes the positional pairing sound. It also removes the "first unused line" guess, which was the root of the nit-39 hole.
- Done well: the capture can never stop the agent's command. A scratch file that can't be made or read falls back to running the command as handed, with the key alone noted.
- I checked the shape of the change, not the shell behaviour. I didn't run the bash and zsh tests, and I left the full suite to the gate.
- NIT: plugins/factory/scripts/factory.py:10394: `cmd_command_run()` now nests its whole body inside a `try/finally` and is one level deeper. A small helper for the hold-and-run part would flatten it, but the diff is correct as it is. {refactor M low}
