DECISION: READY

**Why:** All three round-1 reviews are `VERDICT: PASS`, and the round-1 gate record is PASS. Each Outcome item has a pin in `tests/test_spawn_git.py`, and the change touches only the test harness, with no published interface. `notes.md` records four alternated whole-gate runs with a mean wall of 773.9 s off and 501.9 s on, which is 35.1% under against the 15% bar. 99.7% of git starts took `posix_spawn`.

**Open items:**
- NIT, `docs/CONTRIBUTING.md:~107`: the new text sits mid-paragraph and leaves the next sentence running on from it. It needs a rewrap or a paragraph break. This is minor, and the code and docs reviewers both raised it.
- NIT, `tests/test_spawn_git.py:187`: the `module` value in `test_a_child_importing_conftest_twice_wraps_once_or_not_at_all` is `"first"` only on macOS. A one-line comment would help. The code reviewer raised it.

**Decisions to confirm:** There is no `decisions.md`, and the prompt names no open default or blocking decision.

**For the person at ship:**
- Look first at `tests/conftest.py`, the wrapper on `subprocess.Popen.__init__` and its `_find_git`. The behaviour reviewer didn't read it, and it ran no whole-suite timing of its own.
- `_find_git` replaces `shutil.which`, which departs from the plan's Approach. The plan explains why: `test_factory_agent.py` sets `sys.platform` to `win32`, and a test pins that case.
- No published interface is touched. Nothing under `scripts/`, `plugins/`, `skills/`, `defaults/` or `templates/` changes.

- IMPACT: none — only the test harness changed, and nobody holding the previous release receives anything different.

**Undone items:**
- UNDONE: `.sdlc/round-tests.py`'s `_passed_arguments()` raises `KeyError` when a test file calls a helper module's name that isn't a function through the module (`in_process._Guarded(...)`, `conftest._WHICH(...)`): `_foreign_callee()` maps any `module.attr` call, and `foreign` holds only the module's functions. It broke every `test_round_tests.py` corpus case; this change calls `_Guarded` by a `from` import instead. → seed: Make round-tests.py's `_passed_arguments()` tolerate a non-function module attribute call
- UNDONE: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s `{}` and `x` cases read `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the environment the suite runs in, never unsetting them, so they fail when the gate is run from an agent session that exports them (as `factory.py check` from a builder does). They fail the same with the switch set, so they are not this change's; a `monkeypatch.delenv` of both would fix them. → nit: tests/test_machine.py: Unset BASH_DEFAULT_TIMEOUT_MS and BASH_MAX_TIMEOUT_MS in the bash-timeouts test's `{}` and `x` cases {tests S med}
