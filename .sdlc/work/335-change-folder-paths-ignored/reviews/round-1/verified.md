- KEPT: test: C1: tests/test_folder_ignores.py: no test fails if ship stops checking the files actually in the folder (R9), because every ignored file the ship and landing tests use is also a probe path; add a ship test with a plugin file the probes don't name
- KEPT: test: C2: tests/test_folder_ignores.py: R10 is tested only with dotted names, so nothing fails if ship refuses on a host's own non-dotted ignored file at the folder's root; add that case and assert ship exits 0 without staging it

## Notes

- **What I read:** `intent.md`, `spec.md`, `plan.md`, `tests/test_folder_ignores.py`, the diff of `scripts/`, `tests/test_land.py` and `tests/test_sdlc.py`, and `build/round-1.gate.md`. The gate passed with `./round-check.sh`, scope `round`. The last 80 lines of its output don't show a test count.
- **What I ran:** `git status`, `git diff` and `git grep` over `tests` and `plugins/factory/tests`. I ran no tests, and I didn't run either forced-`_ours` mutation the reviewer reports.
- **C1:** reading the code bears out the claim. `folder_ignores()` always asks about `PROBE_PATHS`, and the ignored files in the ship and landing tests are `runs/builder.sessions`, which is on that list, or `costs.jsonl`, which the probes catch. So the on-disk half of R9 could be removed without any of these tests changing result. The code itself looks right; only the test is missing. A name such as `runs/reviewer-code.sessions` or `build/round-2.md`, ignored by its own name, would cover it.
- **C2:** `_ours()` does reject a non-dotted top-level name that isn't on the list, so the behaviour is right today. R10 covers any file that isn't the plugin's, and only the dotted cases are tested. My search found no other test that covers the non-dotted case.
