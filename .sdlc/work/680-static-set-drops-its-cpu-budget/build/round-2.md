I fixed the one kept line: `docs/CONTRIBUTING.md` no longer says `tests/test_static_gate.py` holds the static set's run under 5 s. I didn't run the full gate.

- **KEPT docs `docs/CONTRIBUTING.md:213`:** done, using the reviewer's wording. The sentence now ends: "A test in the set takes no fixture (`static_gate.offenders()` refuses one), which is what keeps the set small, and `tests/test_static_gate.py` checks that its run passes exactly the tests `STATIC` names." My round 1 search missed this line because it looked for `BUDGET_S`, not "5 s".

No code or test changed this round, so there was nothing new to break and check. Round 1's broken run and the `checks.md` check still stand.

To catch any other line like it, I searched the docs, README, AGENTS.md, the tests, `check.sh`, `plugins/` and `.sdlc/*.md` for "static" near "budget", "CPU" or a number of seconds. That left out the skills' own budget tests. The only match is `CONTRIBUTING.md:79`, the `./check.sh` command line, which names no budget.

I wrote the report to `build/round-2.md`.

- UNTESTABLE: none

## Evidence

- The `git grep` described above over those paths: only `docs/CONTRIBUTING.md:79`.
- `pytest -q tests/test_feature_map.py tests/test_nothing_local.py`: 23 passed.
