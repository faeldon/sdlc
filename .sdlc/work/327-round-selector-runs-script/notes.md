# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## The counts (Outcome's fourth bullet)

Measured on this repo at `8b72e366`, 73 test files, by loading `.sdlc/round-tests.py` and calling
`select()` with a one-line docstring edit to `plugins/factory/scripts/factory.py` against `HEAD`
(the edit put back after).

| | before (text match) | after (syntax tree) |
|---|---|---|
| Rule (e)'s files | 20 | 15 |
| A module-docstring-only edit to `factory.py`, all rules | 22 | 20 |
| A function-docstring-only edit (`_load_evidence()`), all rules | 54 | 51 |

Rule (e) dropped ten files (`test_board_browser`, `test_defaults`, `test_evidence_record`,
`test_feature_map`, `test_metrics`, `test_modules`, `test_readiness`, `test_round_tests`,
`test_skills`, `test_upstream`). Nine only say `--script`; `test_board_browser` starts one through
a shell fixture the rule can't read (`tests/fixtures/board/build.sh` runs `uv run --script`), so
rule (e) no longer picks it. It added five the text rule missed although
they start `factory.py`, `sdlc.py` or a `.sdlc/` script with `sys.executable`
(`test_factory_agent`, `test_function_heat`, `test_gate_queue`, `test_land`, `test_retro`). So a
script change now runs tests that start a process it can reach and that the round gate used to
skip: rule (e) is more accurate in both directions, not only smaller.

The total selection barely moves: most of a script change's selection comes from the name graph
(rule b) and `ALWAYS`, not rule (e). A function-docstring edit counts as a change to that
definition, and its callers' fixed point reaches most of the suite. 321's target (a round gate
under 60 s) is still out of reach for a change to the shared scripts.

## As built, beyond the Approach

- A name in the argv is read through its value, not only constants: `str(FACTORY_PY)` with
  `FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"`, `/`-joined. Most of
  the suite starts a script this way, `[sys.executable, str(FACTORY_PY), …]`, so constants
  alone would have dropped real starters (`test_factory_gate`, `test_factory_seed`). A name is
  read in its own scope first, then the module's, then the module-level names the `tests/`
  helpers assign (a test importing `FACTORY_PY` from `factory_helpers`). Pooling every
  assignment in a file picked `test_board`'s git calls through a `tree` assigned elsewhere.
- A call's result is read only through path conversions (`PATH_CALLS`: `str()`, `Path()`,
  `.as_posix()`, …). Reading through any method picked `test_board` again:
  `sdlc.checkout_of(folder)`, whose receiver `sdlc` was loaded from `scripts/sdlc.py`.
- A script's path is whatever `kind()` calls a script, so `.sdlc/comment-health.py` and
  `.sdlc/function-heat.py` count beside `SCRIPT_DIRS`; a folder alone (`git log -- scripts/`)
  doesn't.
- A test that starts a script through an argv the file can't read (a parameter, an unknown
  call's result, an alias like `real = subprocess.run`) isn't picked by rule (e). It is still
  picked by the name graph and the `@command` rule when the change reaches what it runs, as
  the five files rule (e) newly picks were before this change.

## Left for later

- [x] Skip a docstring-only or comment-only diff to a script altogether (the Approach's out of
  scope): the measurement above shows the name graph, not rule (e), now sets a script round's
  size. → seed: 2026-12-10-8
