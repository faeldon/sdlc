VERDICT: PASS

## Notes

**End-to-end path.** In a fresh scratch repo I put a fake `python` first on `PATH` and ran each script with `uv run --quiet --script`.

- **With the change:** `accept`, the hand gate, `factory.py gate` and `factory.py check` all ran the fake `python`, with `VIRTUAL_ENV` unset.
- **Environment kept:** for the hand gate, factory gate and factory check, the `PATH` the check saw was identical to the one I started with.
- **Gate records:** both the hand gate's and the factory's carried `Python:` after `Exit:`, naming the fake with the `<tmp>` placeholder.
- **Without the change:** the same script against `HEAD`'s scripts found the `python` in the script's own uv environment, with `VIRTUAL_ENV` naming it, so the bug reproduces. That run exits 1 only because its last `diff` finds the extra `PATH` entry.

**Named tests.** The new tests for R1–R4 and R6–R10, and the two existing record and `child_env` tests I ran with them, pass. R5 is covered by `test_every_core_host_command_gets_host_env`. The suite's result for this round is the gate record `build/round-1.gate.md` (PASS, `Scope: round`).

**`checks.md`:** the change has none, so there is no check to predict. There is no `decisions.md` either.

**Seen in my own session, not a failure.** My shell's `PATH` and `VIRTUAL_ENV` held a `factory-…` uv environment, which is the bug in the factory now running this review. The changed scripts keep it because it isn't their own environment, as R1 specifies. A factory with this change would not pass it to an agent session.

**Not run.**
- Windows: I covered it only through the Windows path-shape test on macOS.
- The spec's last Verification item, a factory build on a real host calling a bare `python`, is the person's.
- `lookup`, the cases' `scope` and `run`, `close_cleanup`, the release commands, `archive.command`, the worktree setup and `[ui]` were not run end to end. The two AST tests (the new core one, and the existing factory one in the gate) are what cover their `env=`.

## Evidence

The scratch script `e2e.sh` makes a throwaway repo with a fake `python`, then runs `accept`, the hand gate, `factory.py gate` and `factory.py check` from the plugin folder it is given. I removed the scratch directory afterwards.

$ S="${TMPDIR:-/tmp}/behaviour-332" && sh "$S/e2e.sh" "$PWD" "$(mktemp -d "$S/after.XXXXXX")"

$ S="${TMPDIR:-/tmp}/behaviour-332" && mkdir -p "$S/before-src" && git archive -o "$S/before.tar" HEAD scripts plugins templates defaults guide .claude-plugin && tar -xf "$S/before.tar" -C "$S/before-src"

$ S="${TMPDIR:-/tmp}/behaviour-332" && sh "$S/e2e.sh" "$S/before-src" "$(mktemp -d "$S/before.XXXXXX")"

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -k "host_env" tests/test_modules.py::test_every_core_host_command_gets_host_env tests/test_modules.py::test_the_docs_point_to_the_parking_module

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_autopilot.py::test_child_env_leaves_out_the_plugins_environment tests/test_autopilot.py::test_sdlc_runs_without_the_factorys_environment tests/test_autopilot.py::test_child_env_drops_the_markers_and_sets_the_share tests/test_hand_gate.py::test_the_record_names_the_python_the_check_finds tests/test_hand_gate.py::test_a_path_with_no_python_says_so tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line tests/test_adoption.py::test_a_host_command_finds_the_persons_python
