Agent sessions now hold their machine slot per command by default, and the gaps the trial would have found are closed. Everything is uncommitted on the change's branch.

I reran the two commands the script couldn't accept, unpiped: lint and format pass, and `tests/test_hand_gate.py` with `tests/test_modules.py` pass (233 tests).

The full run through `factory.py check 374` ended with 2 failures out of 6,152. I fixed both and reran the six affected test files (567 passed), but I did not rerun the whole suite afterwards. The script's gate will do that, so that run is not in the Evidence below.
- `test_no_test_takes_a_fixture_it_never_uses`: a new test kept an unused `capsys` argument.
- `test_the_selection_on_this_repo_is_bounded[cmd_ready-24]`: a new test ran `factory.py command-timeout` directly, which made `test_machine.py` count as a file that starts a script. That test only repeated what `test_a_per_command_session_raises_its_calls_timeouts` already covers by running the real hook script, so I removed it.

## What was built, in order
1. **On by default (R1–R4).** The trial switch is gone from `command_slots()` and `COMMAND_SLOTS_TRIAL` is deleted. In `tests/conftest.py`, every loaded copy of `factory.py` now reports no `claude` version, so no test runs `claude --version` and every test session holds its slot for the whole session. The tests that used the switch now set things up another way.
2. **Heredoc and `< file` calls (R5).** The regex that recognises a Bash call (`BASH_TOOL_RE`) now accepts a script without ` < /dev/null`.
3. **Captured scripts (R6).** I made one small paid nested `claude -p` call (haiku) under `claude` 2.1.346. The three scripts it handed the prefix are saved in `tests/fixtures/shell-prefix/`, with the harness's paths replaced by placeholders and `captured.json` recording the version. The capture confirmed the bug: the old regex matched only the plain call, not the heredoc or the redirect. `notes.md` records what ran.
4. **Settings (R9–R12).** From a linked worktree the factory now also reads the main checkout's two `.claude` settings files. A new `prefix_settings()` makes a session fall back when any settings file's `env` sets `CLAUDE_CODE_SHELL_PREFIX`, or has an `env` that isn't an object. A permission list that isn't a list now counts as unreadable, so the session falls back.
5. **A call's own timeout (R7, R8).** A per-command session now gets one `PreToolUse` hook through `--settings`. It runs the new `factory.py command-timeout`, which raises a Bash call's `timeout` by the slot wait. The raise is capped at the session's maximum, never lowers a timeout, changes nothing else and never decides a permission. A fallback session gets no hook.
6. **The wait row (R13).** `_append_wait()` now writes only into a change's existing `runs/` folder, so a hand-built change that waits stays hand-built.
7. **The hand gate on the board (R14–R16).** `sdlc.py` has copies of the factory's `_take_hold()` and `_note_cause()`, plus a shared `_drop_pair()`. While the hand gate waits, its ticket says why (`slots` or `memory`). While it holds slots it keeps a hold file, removed on every way out, so the board counts its slots as used.
8. **Docs (R17).** Updated the factory README, REFERENCE.md, FEATURES.md (new `command-timeout` entry), CONTRIBUTING.md, the build skill and AGENTS.md, which now says core writes three files for the factory.

## Tests added
- **R1/R2:** the fallback test drops `"no trial"` and gains a case for a prefix set in a settings file's `env`.
- **R3:** `test_the_suite_never_reads_claudes_version`. I watched it fail with the conftest stand-in removed.
- **R5:** `test_a_heredoc_command_holds_its_slot` and `test_a_redirected_command_holds_its_slot`, both red against the old regex.
- **R6:** `test_the_captured_prefix_scripts_are_held[plain|heredoc|redirect]`.
- **R7:** `test_a_per_command_session_raises_its_calls_timeouts`, which runs the real hook script end to end, and `test_a_fallback_session_has_no_timeout_hook`.
- **R8:** `test_command_timeout_raises_a_set_timeout_by_the_wait` (4 cases), `test_command_timeout_leaves_any_other_call_as_it_is` (10 cases) and `test_command_timeout_never_decides_a_permission`.
- **R9–R12:** `test_a_rule_in_the_main_checkouts_settings_falls_back`, `test_every_settings_source_is_read_for_bash_rules` (9 sources) and `test_a_settings_env_prefix_falls_back` (4 cases). `test_a_settings_file_is_read_for_bash_rules` gains 4 cases. All were red first.
- **R13:** `test_a_check_on_a_hand_built_change_that_waits_makes_no_runs`, red first.
- **R14–R16:** `test_the_hand_gates_slots_count_as_used`, `test_the_hand_gates_wait_shows_its_cause` and `test_the_hold_copies_are_the_factorys`, all red first.

## Changes from the spec and plan
- **A `checks.md` section instead of a suite test.** The spec names `tests/test_feature_map.py` for the `command-timeout` map entry, but that test doesn't read the factory's commands, so a test there would only pin one line. It is the `checks.md` section *command-timeout has its map entry* instead. `checks.md` also has *The trial switch is gone* and *The docs say per command by default*. All three pass.
- **Fixtures that had no `runs/`.** In `tests/test_gate_queue.py` and `test_machine.py`'s `_agent_change()`, folders that wait now get a `runs/` folder, as a factory run's has, since R13 writes a wait row only into one.

`plan.md` records both changes.

## Left in notes.md
The capture record. The capture also showed that Claude Code runs the person's own hooks through the prefix, and they run without holding a slot, as intended.

No decisions raised.

- UNTESTABLE: none
- PERSON: run one real factory build on a supported `claude` and confirm that a short model-set `timeout` on a call that waited for its slot still runs to the end (Claude Code applying the hook's `updatedInput`), and that a Bash rule in the main checkout's `settings.local.json` makes a linked worktree's session hold its slot whole, the maintainer

## Evidence

$ ! git grep -nE 'COMMAND_SLOTS_TRIAL|SDLC_FACTORY_COMMAND_SLOTS|per-command trial' -- . ':!.sdlc/work' ':!.sdlc/retros'
$ for f in plugins/factory/README.md docs/REFERENCE.md AGENTS.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'per command by default' || exit 1; done && for f in plugins/factory/README.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF "own timeout" || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qF "the hand gate's hold counts on the board" || exit 1; done && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "the hand gate's hold there while it holds its slots" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the three files core writes for the factory'
$ grep -qE '^- \*\*`command-timeout`\*\*: .*Specified: `plugins/factory/README.md`\. Depends on: `command-run`\.$' docs/FEATURES.md
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q tests/test_hand_gate.py tests/test_modules.py
$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_round_tests.py tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/test_feature_map.py
