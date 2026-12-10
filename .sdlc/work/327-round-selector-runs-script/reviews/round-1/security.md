VERDICT: PASS

## Notes

This change has no Critical, High or Medium findings. It edits `.sdlc/round-tests.py`, a tool used only in this repo, and its tests. Nothing in it is shipped to a host.

**Where untrusted input enters.** Two things come from outside the selector:
- **The round's changed paths and fork commit** (`SDLC_CHANGED`, `SDLC_FORK`). `factory.py gate` sets both.
- **The text of every `tests/*.py`.** A change can edit these files itself.

**STRIDE:**
- **Tampering / elevation.** The new reader only runs `ast.parse` and walks the resulting tree. It never runs, imports or evaluates a test file, and it adds no shell or subprocess call. A hostile test file can't get code to run through the selector.
- **Denial of service.** A test file that is deeply nested, or a long chain of names assigned to each other, could make the recursive `_strings`/`_starts` raise `RecursionError`. `main()` already catches every `Exception` and prints `tests/`, so a crash means the whole suite runs, never less. `_joined`'s 256 cap limits how many strings one join can produce. A file that won't parse counts as starting a script. Every failure makes the gate wider.
- **Repudiation / weakening the gate.** A change could edit its own test files so they stop being picked on a script change (for example, by hiding the argv behind a call the reader can't see through). That only narrows the round gate. The landing tip still runs the full `./check.sh`, and so does CI, as the intent's Approach says, so nothing reaches `main` less checked. This is a limit of the round gate by design, not something an attacker can exploit.
- **Information disclosure.** No secrets or logs are involved. The selector prints only test paths.

**Other checks:**
- **Dependencies:** none added. The new code uses only `ast` and `pathlib`.
- **Destructive operations:** none added.
- **Fixture strings in `tests/test_round_tests.py`:** the `subprocess.run([... "--script" ...])` lines are test-file text that the selector parses in a scratch repo. They are never run.
- **D1 (read a name through the value assigned to it):** this makes the selector pick more tests, never fewer. It raises no security concern, and I have no objection.

**What I ran:**
- Read the intent, `decisions.md`, the diff of `.sdlc/round-tests.py` and `tests/test_round_tests.py`, `round-check.sh`, and `main()`'s exception handling.
- Read `build/round-1.gate.md`: PASS at round scope, exit 0, 283 s.
- Searched the added test lines for shell, delete or system calls. The only ones are inside fixture strings.
