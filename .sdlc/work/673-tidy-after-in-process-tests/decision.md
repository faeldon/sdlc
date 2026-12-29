DECISION: READY

**Why:** The three parts of the intent are built, and every round-2 review passes. `_host_scope()` now waits through `_communicate_whole()`. The guard refuses an `sh -c` child that runs either script. The remaining `test_factory_tune.py` launches use the stand-in, and one test stays real. The round-2 gate (`./check.sh --round --remote`) is PASS. Both tests the Outcome names now fail when their mark is removed. The spike test fails on the guard's refusal. The seed test fails on its own count of the `new` launch.

**Open items:** None. Each round-2 reviewer (code, behaviour, docs) returned PASS and raised no CHANGE.

**Decisions to confirm:**
- SETTLED: D2: The approved intent's Approach and open question already choose matching `sdlc.py` or `factory.py` as a word in the `sh -c` text. The guard (`tests/in_process.py`) is test-only. The round-2 code review accepts the trade-off, and its test shows `sh -c "echo sdlc-py"` still runs.
- SETTLED: D4: The intent's Outcome says each of the two tests fails when its mark is removed, and this default keeps that text as written. `tests/test_factory_seed.py` counts the `sdlc.py new` child launch, and `test_the_seed_and_spike_boundary_tests_fail_unmarked` shows both tests failing unmarked. The round-2 code and behaviour reviews both accept it, and the change touches only tests.

**What the person should see at the landing:**
- SHOWN: D3, the finding that the intent's claim about the seed test starting an `sh -c` child was wrong. The seed test is made to fail unmarked by D4's count, not by the guard. The Outcome still holds, but its mechanism differs from the intent's wording.
- SHOWN: Two optional, low-value nits remain: the guard's regex also matches a command that only mentions a script name (`tests/in_process.py:100`), and `docs/CONTRIBUTING.md:134` could mention the `sh -c` refusal. Neither blocks the landing.
- SHOWN: The round-2 builder report says the full `factory.py check` wasn't run in-session. The round gate record is PASS.

**For the person at ship:** Start with `tests/test_factory_seed.py:880` and `tests/test_land.py::test_the_seed_and_spike_boundary_tests_fail_unmarked`. Then read `_host_scope()` in `scripts/sdlc.py` and `_script_argv()` in `tests/in_process.py`. No published interface is touched.

- IMPACT: none — only a test harness, tests and the internal wait inside `_host_scope()` changed. A host's scope timeout behaves as before.

`notes.md` doesn't exist for this change, so no undone items need a disposition.
