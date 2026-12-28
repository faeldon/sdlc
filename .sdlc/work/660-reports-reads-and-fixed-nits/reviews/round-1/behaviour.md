VERDICT: PASS

## Notes

- **`## The patch answers part asks for BUILT lines`:** I expect it to exit 0.
  - The `answers` part of `prompts/patch.md` (line 12) holds "- BUILT: D<n>: <what you built>". The `[^#]*` span has no `#` in it, so the first grep matches.
  - The `main` part (line 8) has no `BUILT:`. The second grep's `grep -c` prints 0 and `grep -qx 0` accepts it.
- **`## The docs say a read outside the checkout is slot-free`:** I expect it to exit 0. I read each of the six patterns against the text as it stands. Each one matches across line wraps, which `[[:space:]]+` allows.
  - README, line 674: "outside the folder it runs in but a regular file".
  - README, line 676: "`/proc` or `/sys`, a FIFO, a socket, a directory".
  - `MACHINE.md`, line 29: "or a regular file outside it, with".
  - `MACHINE.md`, line 30: "naming `/dev`, a FIFO or a directory".
  - `REFERENCE.md`, line 664: "a regular file outside it, takes no slot".
  - `REFERENCE.md`, line 665: "anything under `/dev`, a FIFO or a directory".
- **Nothing was left unrun** apart from `checks.md`, which I read and did not run. I did not rerun the gate or the full suite.

## Evidence

- **Gate record:** `build/round-1.gate.md` says PASS. It is attempt 1 of `./check.sh --round --remote`, Scope: round, exit 0, tree unchanged.
- **Targeted tests:** I ran only the 13 tests the spec names for R1–R15, with `-n ${SDLC_CPUS:-2}`.
  - `test_factory_agent.py` (R1–R4): the builder's own report, the appended report, the keep rule, and redaction of a kept report.
  - `test_patch_round.py` (R5–R6): a patch report missing its BUILT lines, and the BUILT mend.
  - `test_machine.py` (R8–R10): a regular file outside the checkout is slot-free, anything else holds, and the acceptance list stays strict.
  - `test_land.py` and `test_factory_loop.py` (R12–R14): a nit a done patch round fixed is not filed, only a done round counts, and the landing's findings say a patched nit is fixed.
  - `test_factory_ui.py` (R15): a planted PNG never stands in for a shot.
  - All 13 passed in 8.9s.
- **End-to-end path:** the spec names no command a person runs. The closest path is these tests, which drive `cmd_agent`, `patch-verdicts`, `slot_free` and the landing's nit listing. Each behaves as the spec says.
- **Checks:** I read the prompt and doc text only, as listed under Notes.
