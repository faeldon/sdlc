# 321-fast-round-gate — entries

## [2026-12-08-35] [idea] Narrow the round selector's run-a-script rule to tests that really run one

Left undone by 321-fast-round-gate, carried forward when it landed: Rule (e) of `.sdlc/round-tests.py` (a test whose text holds `uv_run` or `--script`) adds 20 test files to any script change, several only because a docstring or a skill's literal says `--script`. Reading the test's code for a subprocess call would narrow it; the spec words it as text, so it stays.
See .sdlc/work/321-fast-round-gate/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-36] [nit] only `run_digest()` itself is tested with a `round_check`; no test sets one on the base branch and runs `start`, `hold` and the release, so dropping the argument at one of its four call sites would pass, and a held build would then read as a changed run

Raised by the test review of 321-fast-round-gate, round 2: tests/test_factory.py:357: only `run_digest()` itself is tested with a `round_check`; no test sets one on the base branch and runs `start`, `hold` and the release, so dropping the argument at one of its four call sites would pass, and a held build would then read as a changed run

Theme: tests
Paths: tests/test_factory.py
Cost: S
Value: med
Raised by: 321-fast-round-gate (correctness)
