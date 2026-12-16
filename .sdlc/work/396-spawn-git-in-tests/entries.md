# 396-spawn-git-in-tests — entries

## [2026-12-16-5] [idea] Make round-tests.py's `_passed_arguments()` tolerate a non-function module attribute call

Left undone by 396-spawn-git-in-tests, carried forward when it landed: `.sdlc/round-tests.py`'s `_passed_arguments()` raises `KeyError` when a test file calls a helper module's name that isn't a function through the module (`in_process._Guarded(...)`, `conftest._WHICH(...)`): `_foreign_callee()` maps any `module.attr` call, and `foreign` holds only the module's functions. It broke every `test_round_tests.py` corpus case; this change calls `_Guarded` by a `from` import instead.
See .sdlc/work/396-spawn-git-in-tests/notes.md in its commit.
Raised 2026-12-16.

## [2026-12-16-6] [nit] Unset BASH_DEFAULT_TIMEOUT_MS and BASH_MAX_TIMEOUT_MS in the bash-timeouts test's `{}` and `x` cases

Left undone by 396-spawn-git-in-tests, filed as a nit when it landed: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s `{}` and `x` cases read `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the environment the suite runs in, never unsetting them, so they fail when the gate is run from an agent session that exports them (as `factory.py check` from a builder does). They fail the same with the switch set, so they are not this change's; a `monkeypatch.delenv` of both would fix them.
See .sdlc/work/396-spawn-git-in-tests/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 396-spawn-git-in-tests
