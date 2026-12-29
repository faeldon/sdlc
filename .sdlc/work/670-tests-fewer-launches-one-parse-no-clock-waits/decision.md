DECISION: READY

**Why:** The change touches only tests, docs and `pyproject.toml`. The reviewers' round 1 verdicts are all PASS, and the code reviewer confirms `scripts/`, `plugins/factory/scripts/`, `conftest.py` and `check.sh` are untouched (R22). The round gate is green. Each removed clock bound was replaced by a relative signal or a marker, and each caching change has a test that fails if the cache is edited in place. The person's steps are measurements and stability runs the repo can't do unattended, so none of them stands in for a test it could run.

**Open items**
- None. The docs reviewer's one nit (`docs/CONTRIBUTING.md:125` doesn't say where the in-process tests are) is minor and low-value.

**Decisions to confirm**
- SETTLED: D1: The spec's `checks.md` rules and the reviewers' reading settle it. Both read each section against the code and found the grep counts and absences prove each named fact. The read-only list accepts grep and refuses `ast`, so the factory can run these unattended.
- SETTLED: D2: R22 forbids script changes, and `sdlc.py` calls `proc.communicate()` with no seam a test could wrap. The test keeps its real 3 s limit, and the seam is carried forward in `notes.md`.
- SETTLED: D3: R15 says a bound is never just removed, and the code reviewer checked the replacements: `red < slow`, a poll-count cap, and a shifted pool clock. A wait that never ends still fails.
- D4 and D5 are `finding` lines. They are shown below and are not decisions.

**What the person should see at the landing**
- SHOWN: D4: R2's claim that the guard fails each of its five tests unmarked doesn't hold for `test_open_seed_writes_the_approved_intent`, `test_spike_check_holds_the_pool_and_writes_no_record` and `test_spike_runs_only_git_and_sdlc`. R2 names `test_the_boundary_set_is_named` as a check, and that test holds their marks, so the requirement is still covered. The spec wording is the part that is off.
- SHOWN: D5: The remote mirror's Actions budget runs out in about 0.9 days, before the month resets on 2027-01-01. After that, round gates fall back to running on this machine.

**A check only the person runs**
- PERSON: Plant the spec's seeded faults and see each converted file fail. The faults are a wrong heading from `open-seed`, and `[machine] slots = 1` for the rendezvous. The maintainer runs this.

**For the person at ship**
- Look first at the guard in `tests/in_process.py` (`_Guarded`, `run_main`, `REAL_PROCESS_TESTS`), then at the converted seed and spike files, and at the clock-bound replacements in `test_remote_gate.py` and `test_factory_park.py`.
- No published interface is touched.

- IMPACT: none — only tests and docs change, and nothing anyone receives is different.

**Undone items**
- UNDONE: `tests/test_host_cases.py`'s `test_a_timed_out_scope_takes_its_children_with_it` keeps its real 3 s limit: `sdlc.py` calls `proc.communicate()` there directly, with no `_communicate_whole` seam a test could wrap, and R22 keeps `scripts/` unchanged. A seam there would let it shorten only the hanging scope's limit, as the acceptance tests now do. → seed: Add a communicate seam in sdlc.py so the timed-out-scope test can shorten its limit
- UNDONE: `tests/test_factory_tune.py` still sends `REAL_SDLC` through a real launcher in the tests past `_no_core_run`, beyond the one R5 keeps; they could go through `sdlc_stand_in` too. → nit: tests/test_factory_tune.py: send the remaining REAL_SDLC calls through sdlc_stand_in {tests S low}
- UNDONE: Three of R2's five tests (`test_open_seed_writes_the_approved_intent`, `test_spike_check_holds_the_pool_and_writes_no_record`, `test_spike_runs_only_git_and_sdlc`) pass unmarked under the in-process mode, because their child is a `sh -c`, the stand-in, or their own `Popen`. Only `test_the_boundary_set_is_named` holds their mark. A guard that also refused `sh -c "…sdlc.py…"` would catch the first two. → seed: Make the in-process guard also refuse sh -c children that run sdlc.py
