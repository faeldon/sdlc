VERDICT: CHANGES

- CHANGE: tests/test_modules.py: R3/R4 aren't proven for the resolve and landing rebases; putting `{**os.environ, "GIT_EDITOR": "true"}` back at `scripts/sdlc.py` `cmd_resolve()` (about line 6077) or `plugins/factory/scripts/landing.py` (about lines 2184 and 3876) lays the plugin's `PATH` and `VIRTUAL_ENV` back over `host_env()` and passes every new test, because `test_every_git_call_gets_git_env` reads only the `env=` of the `subprocess` call (`git_env(env)` / `factory.git_env(env)`), never the dict handed to it; add an assertion that no dict holding a `GIT_*` key in `scripts/` or the factory's scripts spreads another mapping, or a behaviour test that runs these paths with a fake plugin prefix and checks every git child's `PATH`
- CHANGE: tests/test_modules.py: R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it

## Notes

- NIT: tests/test_modules.py:984: `_given_git_env` accepts a bare `git_env(...)` in any file, so a local copy in `landing.py` or `autopilot.py`, which R2 forbids, would pass; assert that only `sdlc.py` and `factory.py` define `git_env` {tests S low}

**Requirement map**

| Requirement | Test | State |
|---|---|---|
| R1 | `test_git_env_is_host_env_with_its_overrides` (portable through the module mark) | covered |
| R2 | the extended `test_the_copies_of_host_env_are_sdlc_s` | the pin is covered; "no copy elsewhere" is the nit above |
| R3 | `test_every_git_call_gets_git_env` | direct `subprocess` sites are covered; the override path is the first CHANGE |
| R4 | the static test and the existing resolve, train, host-cases and push tests | partial, see both CHANGEs |
| R5 | `test_a_git_hook_finds_the_persons_python` | covers `new`'s `worktree add` and close's `Close` commit; the builder reports seeing it fail with those two `env=` removed |
| R6, R7 | `test_the_factory_s_git_calls_get_git_env` | covered; it passes `GIT_EDITOR` to `_git_run` itself, so it says nothing about what the landing's callers pass |
| R8 | the `--no-verify` count in the static test | covered |
| R9 | the extended `test_the_docs_point_to_the_parking_module` | covered for AGENTS.md, which is all R9 asks a test to check |

- The static test also catches git argvs built in a variable, and its floor of 31 and single named exemption stop it passing on an empty scan.
- The change has no `checks.md`.

**Runs**
- The gate record (`build/round-1.gate.md`) is `PASS`, exit 0, `./round-check.sh` with `Scope: round`. Its last 80 lines show no test count. The builder's report says 5439 passed and 55 skipped.
- I ran `uv run --group dev pytest -q tests/test_modules.py::test_every_git_call_gets_git_env tests/test_windows.py::test_git_env_is_host_env_with_its_overrides tests/test_land.py::test_the_factory_s_git_calls_get_git_env`: 3 passed.
- Both CHANGEs come from reading the code and tests. I edited nothing, so I ran no mutation.
