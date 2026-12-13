VERDICT: CHANGES

- CHANGE: tests/test_machine.py: R3/R4: no test runs `command-hook` through the real script, so its `@command` registration and `cli_command_hook` can break with every test passing. The R4 tests call `cmd_command_hook` directly, and the R3 test only splits the hook string into words. A parser mismatch exits 2, which on a `PreToolUse` hook would block every Bash call. Add a test that takes the hook's command from `command_settings()`, runs it with `bash -c` and `_hook_input()` on stdin, and asserts exit 0, the `updatedInput` rewrite and the id in that session's log.
- CHANGE: tests/test_machine.py: R5: no test fails if `_agent_shell()` ignores `SHELL` and runs `sh -c`. The test commands are all plain `sh`, and the R9 stand-in matches against `_agent_shell()` itself. Add a test asserting `_agent_shell("x") == [<SHELL>, "-c", "x"]` with `SHELL` set, and `["bash", "-c", "x"]` with it unset.

## Notes

- NIT: tests/test_machine.py:1819: R1's "at least `COMMAND_SLOTS_FROM`" is tested only at 2.1.325 and 2.1.346, so changing `<` to `<=` in `command_slots()` passes; add a case at exactly `COMMAND_SLOTS_FROM` that keeps per-command holds on {tests S med}
- NIT: plugins/factory/scripts/factory.py:8452: the audit's `note` in the output of `cmd_autopilot_agent()` and `cmd_seed_spec()` has no test; only `cmd_agent()`'s is asserted {tests S low}

**Requirement coverage**
- **R1:** covered by the parametrized fallback test, the other-version marker test and the version-parsing test, apart from the boundary nit.
- **R2:** covered.
- **R3:** the argv and fallback tests are sound; the hook string is never executed (first CHANGE).
- **R4:** well covered at function level: rewrite, timeout cap, untouched inputs and no permission decision.
- **R5:** hold, exit code, signal, share, working directory and use row are covered; the choice of shell is not (second CHANGE).
- **R6–R9:** each has a test that would fail without the behaviour. The R8 test also shows that the fallback blocks the gate.
- **R10–R12:** covered. R11 reads the stream fixture, sub-agent calls included.
- **R13:** covered by the check below. The wording of the docs is left to the docs pass.
- **R14:** left to the existing `tests/test_windows.py`.

**checks.md:** "The feature map lists command-hook and command-run" greps two short line-start tokens, both of which are in the `docs/FEATURES.md` diff. I expect it to pass now, fail without the change and leave the tree unchanged. I did not run it.

**The run:** `build/round-1.gate.md` records `Verdict: PASS`, `Exit: 0`, `Scope: round`, `Command: ./round-check.sh`. Its last 80 lines hold no pytest summary, so I have no test count from the gate. I ran no tests; both CHANGEs rest on reading the diff and searching `tests/`.
