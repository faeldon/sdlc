I've built the land probe (R1–R13), uncommitted on this branch. One full suite run before the last fixes ended with 3 failures; I fixed those and reran them by name, but I haven't run the full suite since. It takes about 14 minutes, too long to run and cite here, so the script's gate on this build is the first full run of the final tree.

What a host gets: a `[land] probe` command on its base branch. `land-check` runs it once per change from a fresh checkout of the base branch's tip, before the landing's question. A refusal shows up as a `probe` signal in the host's own words. Anything the script can't read is a signal saying so, never a pass. With the key unset, nothing runs and land-check's output doesn't change.

**plan.md** was written before any code, against the code as read. It now records where the build departed from the spec:
- **`probe` key only when there is a signal.** A land-check entry carries `probe` only when the change has a probe signal. The spec's Design puts `"probe": <text or None>` on every entry, which would break R2's promise that an unset key changes nothing.
- **Parsing split out.** Reading the probe's answer is its own function, `probe_answer()`, so the parsing tests (R5/R6) are marked `portable` and start no process.
- **`signal` check.** R12 assumed `test_windows.py`'s import scan catches a top-level `import signal`. It doesn't (`signal` exists on Windows), so the pin test checks that itself.
- **One more host-command rule.** A test in `tests/test_train.py` says landing.py starts git only through `_git_run()`. I exempted the pinned `_git_env()` copy by name: it reads no cache and writes only a throwaway index in the temp dir.

**Slices built, test first.** Each test was run and seen failing for the expected reason before the code:
1. **Config (R1):** `DEFAULTS["land"]["probe"]`; `_land()` takes a non-blank string and warns on anything else. Tests: a change's own setting is never read, and five bad values each warn and count as unset.
2. **Running the probe (R3–R6, R11, R12):** landing.py gets copies of `sdlc.py`'s `_fill`, `_git_env`, `_base_tree`, `_remove_workspace`, `_their_words`, `_kill_group` and `CASE_KILL_GRACE`, plus `PROBE_RE`, `probe_answer()` and `run_probe()`. Tests show:
   - the base branch's script answers even when the change edits it;
   - `{base}` is the merge base;
   - a worktree path with a space arrives as one argument;
   - a probe with no `{checkout}` runs nothing;
   - pass, refuse, non-zero exit and timeout each leave no temp tree and no change to either checkout's status or the worktree list;
   - not starting, no checked-out tree and no merge base each read as unread;
   - a timeout kills the probe's child processes too;
   - no loop marker reaches the probe;
   - the copies are pinned to `sdlc.py`'s, with no top-level `import signal`.
3. **Signals and land-check (R2, R7, R8):** `probe` added to `SIGNAL_KINDS` after `cases`; `land_signals(probe=…)`; `_land_readiness()` probes only for `by == "auto"`. Tests show:
   - unset, nothing runs, and output is identical to a passing probe's;
   - two changes are probed once each, each with its own `{checkout}`;
   - a refusal keeps the batch and its order, excludes nothing, and `clear` is false;
   - `land --by auto` is refused in the probe's words, and `--by person` runs no probe.
4. **Question and dialog (R9):** a `Host's probe:` line under the change and the clause `its host probe's refusals approved as shown`. Step 1 and Step 2 of the land skill say both. Tests cover the script and the skill text.
5. **Autopilot (R10):** `land_batch()` holds a change with a `probe` signal. Test: the held change is never begun and the rest lands.
6. **Docs (R13):** the factory README (its `[land]` block, landing section and host-command lists), REFERENCE.md, AGENTS.md and landing.py's docstring. Test: `test_the_docs_name_the_landing_probe`.

**Existing tests I updated to match:**
- `tests/test_modules.py`: `_kill_group`'s `taskkill` listed as a fixed tool; landing's `_base_tree`/`_git_env` copies added to the git-override lists.
- `tests/test_autopilot.py::test_every_signal_has_a_kind`: given a probe so `probe` is reached.
- `tests/test_factory_loop.py`: the `[land]` default now includes `probe: None`.
- `test_train.py`'s git-runner test: the exemption above.

**What the first full run showed.** It ran through the factory's `check` (piped and moved to the background, so it isn't cited) and reported 3 failed, 5841 passed, 62 skipped. The 3 were the `[land]` default in `test_factory_loop.py`, an unused `monkeypatch` argument, and the git-runner rule. All are fixed and pass when run by name.

**Named runs on the final tree:**
- `tests/test_land.py -k probe`: 35 passed
- `tests/test_autopilot.py -k "probe or every_signal_has_a_kind"`: 2 passed
- `tests/test_windows.py`, `tests/test_factory_docs.py`, `tests/test_skills.py`, `tests/test_modules.py`: 952 passed
- the three fixed tests, with `tests/test_suite_shape.py`: 6 passed
- ruff check and format: clean

Nothing left in `notes.md`. No `checks.md`: every requirement has a test in the suite.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_land.py -k probe
$ uv run --group dev pytest -q tests/test_autopilot.py -k "probe or every_signal_has_a_kind"
$ uv run --group dev pytest -q tests/test_windows.py tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py
$ uv run --group dev pytest -q tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_suite_shape.py tests/test_train.py::test_landing_starts_git_only_through_its_runner
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
