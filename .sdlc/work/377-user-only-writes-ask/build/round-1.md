I built the user-only guard: a new `PreToolUse` hook that refuses a skill's `sdlc.py` write steps unless the person started that skill. All the named tests pass. My one full-suite run was red with 4 failures: I fixed two, and the other two are caused by my session's environment, not this change. Nothing is committed.

This time `sdlc.py drift` ran on its own, unpiped, and reports nothing to draft. I also reran `tests/test_guard.py` on the file as it now stands: 47 passed.

**Slices built**
1. **Which commands are guarded (R2, R3, R10, R11, R12).** New script `scripts/guard.py`, with no dependencies. `guarded()` works out the guarded commands from the skills themselves: each `sdlc.py` command a skill's rules grant, less `READ_ONLY`, mapped to the skills that grant it. Today that's 22 commands, including `new`, `sync`, `ship`, `close`, `drop`, `base` and `release`. The script keeps its own copy of `READ_ONLY` and reads the transcript through `metrics.py`, loaded by path. `tests/test_windows.py` now lists `guard.py`.
2. **Deciding a call (R4–R9).**
   - A call is denied when the newest skill the person started doesn't grant every guarded command in it.
   - It passes silently inside its own skill, for both the typed and the text form. The interview, dialogs, skill bodies and tool results that follow don't break this.
   - It asks when the transcript can't be read.
   - It prints nothing on any call it doesn't guard, and never reads `metrics.py` or the transcript for one.
   - It exits 0 on every path and never returns `allow`.
3. **The hook (R1).** `hooks/hooks.json` now has two entries. The update check is unchanged apart from the file's description; the new entry is `PreToolUse` on `Bash|PowerShell`, with a 10-second timeout. `test_sdlc_loads_nothing_from_plugins` now checks for exactly these two.
4. **Docs (R13, R14).** I updated `guide/process.md`, `skills/setup/drafts.md`, `docs/REFERENCE.md` (a new *The user-only guard* section), `AGENTS.md` and `docs/FEATURES.md`, and added a row to `docs/CONTRIBUTING.md`. `checks.md` holds the check *User-only steps are documented*, which failed before these edits and passes now. I re-recorded `.sdlc/setup.json`.

**Tests added:** `tests/test_guard.py` has 47 tests, marked `portable`, covering R2–R10 and R12. The transcripts use `test_metrics.py`'s own helpers, and the requirements and `_bash_rules` checks import from `test_skills.py`. The tests ran first and failed because `guard.py` didn't exist yet. The two-hook test also failed before I edited `hooks.json`.

**The full suite run** (`factory.py check 377`) had 6,225 passes and 4 failures:
- **`test_the_selection_on_this_repo_is_bounded`, `cmd_ready` and `folder_ignores`:** the test-selection script now also picks `test_guard.py`, because it starts `guard.py` as a process and passes `status`/`vet` in its command strings. I raised both measured limits by one and recorded why in the test's docstring. It passes now.
- **`test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`, 2 cases:** the test reads the timeout variables my builder session sets. It passes with those unset. It isn't this change's problem, so I logged it in `notes.md`.

**`plan.md` changes:** added the `docs/CONTRIBUTING.md` row and the `test_round_tests.py` limit change.

**`notes.md`:** the `test_machine` timeout leak, and a placeholder for the timing figure from your Verification step 6.

- DECISION: [default] Raise the test-selection limits for `cmd_ready` (24→25) and `folder_ignores` (61→62) for `tests/test_guard.py`, the way 355 did for `_resolve_trunk`? Going ahead with the raise unless told otherwise.
  - OPTION: raise by one — keeps `test_guard.py`'s end-to-end process run and its command strings; a round that changes those functions runs 0.7s more of tests
  - OPTION: change `test_guard.py` so the selector skips it (drop the process test, build command strings indirectly) — limits stay; the end-to-end shape is no longer tested, and the test is shaped to dodge the selector
  - WHY: the selector is being conservative, it already has a precedent for this, and the cost is under a second

- UNTESTABLE: none
- PERSON: run the spec's Verification 1–6 in a live session (`claude --plugin-dir <path-to-clone>`): a deny in `auto` and in `bypassPermissions`, no extra prompt inside `/sdlc:intent` and `/sdlc:ship`, `!` not refused, and the added delay on a plain `ls`. These depend on how Claude Code itself behaves (A1, A2), the maintainer

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_guard.py tests/test_skills.py tests/test_windows.py tests/test_modules.py tests/test_feature_map.py tests/test_defaults.py tests/test_update.py tests/test_round_tests.py
$ uv run --group dev pytest -q tests/test_guard.py
$ uv run --group dev pytest -q -m portable tests/test_guard.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py
$ uv run --quiet --script scripts/sdlc.py accept 377
$ uv run --quiet --script scripts/sdlc.py drift
$ claude plugin validate --strict .
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
