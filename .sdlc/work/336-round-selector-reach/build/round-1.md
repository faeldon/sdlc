I've built everything but R5, and stopped there. R5's caps can't be met at depth 2 with R4 as the spec words it, and the spec says to stop and escalate with the measured counts in that case. The tree works and nothing is committed.

## What changed in `.sdlc/round-tests.py`
- **Bounded reach (R1, R2):** a changed definition's callers are now followed only 2 hops (`CALLER_DEPTH`). A caller read by more than 10 definitions (`HUB_READERS`) is taken, but its own callers aren't followed. The old full walk is kept, because rule (e) still uses it.
- **Quoted command names (R3):** a command's name now picks a test only where an argv is built: a call's positional argument, a list or tuple passed to a call, or a list or tuple assigned to a name.
- **Rule (e) (R4):** the tests that start a script as a process now run only when `main` or a command reaches the change, or when the selector can't tell (a module-level change, no top-level `main()`, or a script that won't parse).
- **`select_names(root, names)`:** the part of `select()` that follows changed names, with no git call. `select()` calls it with the can't-tell flag.
- The module docstring states the new rules.

## Tests added to `tests/test_round_tests.py`
- **R1:** a caller 3 hops up is not picked; a hub's caller is not followed; a changed hub still picks its direct callers.
- **R3:** the command name in a dict, a comparison, an assert or a `for` tuple picks nothing; `run_script(root, "tidy")` and `argv = ["tidy"]` both pick.
- **R4:** an unreached definition doesn't pick the process-starting tests; a definition a command reaches, or `main` itself, does.
- **R6:** the corpus (3 cases) and `KNOWN_MISSES` (empty), with the bound test.
- **R8:** `select_names()` with `subprocess.run` made to raise. **R9:** the docstring and the two bounds.
- **R2:** the chain test is renamed to `…_within_caller_depth`, its body unchanged.

I saw each new test fail first. R4's and R8's were also checked by reverting or injecting code to confirm they fail for the right reason. The test files, 290 tests in all, pass, and ruff is clean.

## Measured on this checkout
| Changed | before | R5 cap | after |
|---|---|---|---|
| `evidence_problems` | 42 | 21 | 32 |
| `queue_order` | 57 | 28 | 25 |
| `cmd_ready` | 24 | 12 | 24 |
| `render_issue` | 29 | 14 | 24 |
| `folder_ignores` | 63 | 31 | 61 |
| `_resolve_trunk` | 68 | 34 | 48 |

Only `queue_order` meets its cap. All six are reached by `main()` or a command, so R4 keeps the 17 process-starting tests for each. With the 6 always-run tests that makes a floor of 22 files, above two of the caps.

Without those tests, depth 2 still leaves `folder_ignores` at 60 and `_resolve_trunk` at 38. Every hub value from 3 to 10 gives the same, and depth 1 breaks R2. `notes.md` has the table of narrower variants.

**The miss-rate corpus is weak.** Only two gate attempts failed in 321–335, both at the landing: 322 and 324. Every file they failed on is in the always-run set, so the corpus can't yet tell a narrow selector from a wide one.

## Plan and notes
- **`plan.md`:** step 5 now says the R5 bound test waits for this decision.
- **`notes.md`:** the before-and-after table, the variants, the corpus, and two follow-ups:
  - rule (e) still runs everything on any change to a module loaded by path, since none defines `main()`;
  - no round gate record in the window holds a failure.

- DECISION: [blocking] R5's caps can't be met at depth 2 under R4 as worded (measured: 32, 25, 24, 24, 61, 48 against caps 21, 28, 12, 14, 31, 34). How should it go? Recommend running R4 on the bounded reach and setting R5's caps to the counts that gives.
  - OPTION: R4 on the bounded reach, R5 caps set to its counts (21, 13, 24, 8, 61, 38) — the biggest cut that keeps R1 and R3 as written; a change deep under a command runs the process-starting tests only at the landing
  - OPTION: keep the spec's design, R5 caps set to the measured counts (32, 25, 24, 24, 61, 48) — no new risk; `cmd_ready`, `render_issue` and `folder_ignores` barely move, so the round median falls little
  - OPTION: R4 on the bounded reach, quotes only from commands one hop away, and a hub's own readers not run (21, 13, 24, 8, 48, 6) — the most cut; changes R1 ("a hub is taken") and R3, so it needs a spec change
  - OPTION: escalate back to the spec — no cap is wrong by accident, but the build waits for a new spec
  - WHY: `cmd_ready` is a command, so no variant goes below 24 for it while rule (e) keeps its point; the caps were set before any measuring (spec-questions.md)
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_round_tests.py tests/test_windows.py tests/test_suite_shape.py
$ uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
$ python3 /tmp/measure336.py
$ python3 /tmp/grid336.py

I built the rest of 336 on your D1 answer: rule (e) now uses the bounded reach, and the R5 caps are 21, 13, 24, 8, 61, 38. The selector meets all six. The selector and its test file pass with the always-run set, 1,079 tests in all, and ruff is clean. Nothing is committed.

## What changed
- **Rule (e) (R4):** the tests that start a script as a process now run only when `main` or a command is within `CALLER_DEPTH` hops of the change. They still always run when the selector can't tell: a module-level change, no top-level `main()`, or a script that won't parse.
- **`reach()`** now returns only the bounded set. The full walk isn't needed any more, so it isn't computed. `_reach()` stays for `callers()` and `runners()`.
- The module docstring's rule (e) paragraph says the same.

## Tests
- **R4:** the existing entry-point test gains a case where a command sits three hops above the change. I saw it fail before the code change.
- **R5:** `test_the_selection_on_this_repo_is_bounded`, one case for each of the six definitions with D1's caps. Five of the six failed before the change.

## Measured on this checkout
| Changed | before | cap (D1) | after |
|---|---|---|---|
| `evidence_problems` | 42 | 21 | 20 |
| `queue_order` | 57 | 13 | 12 |
| `cmd_ready` | 24 | 24 | 24 |
| `render_issue` | 29 | 8 | 8 |
| `folder_ignores` | 63 | 61 | 61 |
| `_resolve_trunk` | 68 | 38 | 38 |

## One thing to know
`tests/test_round_tests.py` now names all six definitions as R5's own data, so it picks itself for each. Counted in, four of the six would exceed D1's caps by exactly one. When D1 was measured, the file only named two of them. The R5 test leaves the file itself out, so the caps stay exactly as you set them. That's raised below as a default.

## Plan and notes
- **`plan.md`:** records that `reach()` returns only the bounded set, rule (e) follows D1, and the R5 test leaves out its own file.
- **`notes.md`:** the after table replaces round 1's, which is kept below it. One follow-up is added: each R5 and R6 case runs the selector over the whole checkout. That took 3–12 seconds a call on this loaded machine, against about 3 earlier. A cache would cut it, but it must not go stale on the scratch repos that change between calls.
- The spec's boundary check passes: no change to `round-check.sh`, `plugins/factory`, `scripts/`, `.sdlc/config.toml` or `.sdlc/SDLC.md`.

- DECISION: [default] The R5 test leaves `tests/test_round_tests.py` itself out of each count, since it names all six definitions as its data. Going ahead with that unless told otherwise.
  - OPTION: leave the file itself out — D1's caps stay exactly as set; the bound measures the selector against the rest of the suite
  - OPTION: count it and raise four caps by one (cmd_ready 25, render_issue 9, folder_ignores 62, _resolve_trunk 39) — counts every pick; loosens D1's numbers
  - WHY: the file picks itself only because R5's own data names each definition; D1's counts were measured before it did
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_round_tests.py tests/test_windows.py tests/test_suite_shape.py
$ uv run --group dev pytest -q -n auto tests/test_round_tests.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_windows.py tests/test_suite_shape.py
$ uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
$ python3 /tmp/count336.py
$ git diff --quiet HEAD -- round-check.sh plugins/factory scripts .sdlc/config.toml .sdlc/SDLC.md
