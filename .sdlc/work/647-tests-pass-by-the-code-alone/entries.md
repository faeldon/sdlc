# 647-tests-pass-by-the-code-alone — entries

Retire 2026-12-28-2: taken in by 647-tests-pass-by-the-code-alone

## [2026-12-28-19] [idea] Find why the autopilot real-subprocess landing test sometimes ends held on session-start.jsonl

Left undone by 647-tests-pass-by-the-code-alone, carried forward when it landed: 619's red full check (its builder's call 73, 2026-12-27, output sent to /dev/null) was the gate mirror's run 52042763539: `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` ended `held`, not `landed`, with `runs/session-start.jsonl isn't a record the script wrote`. The next run, nothing changed in between, passed. It is none of 647's three tests, and its cause wasn't looked for here: a seed of its own, a bug.
See .sdlc/work/647-tests-pass-by-the-code-alone/notes.md in its commit.
Raised 2026-12-28.
