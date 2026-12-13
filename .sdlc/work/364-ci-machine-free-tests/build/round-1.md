Both tests now pass whatever machine runs them. Each also fails on macOS when the Linux runner's conditions are forced on it, which is how CI has been failing. Only the two test files changed; I committed nothing and left everything for the landing. This is Tier 1 and touches two files, so there is no `plan.md`.

**The evidence test** (`test_a_cited_heredoc_and_the_line_after_it_count_as_run`)
- I made it fail here first by setting the machine's temp dir to `/tmp`, as on Linux. It then failed exactly as on CI: the record showed `python3 <tmp>/probe.py` instead of `python3 /tmp/probe.py`.
- The fix writes the probe to the relative path `scratch/probe.py`. No temp-dir or home-dir redaction can touch it, so the test still requires the command to be recorded word for word.
- The `/tmp` setting stays in the test, so a probe path that can be redacted fails on macOS too, not just on Linux.

**The UI test** (`test_the_ui_and_ux_reviews_of_a_round_run_at_once`)
- I made it fail here first by setting the core count to 1, and the 20-second barrier broke as it does on CI.
- Pinning the pool at twice a UI reviewer's weight (4 slots) was not enough, and the intent's Approach doesn't cover why. Agents may only use the top `slots − gate_weight + 1` slots of the pool (`slot_range`), where a gate takes three quarters of it. A pool of 4 therefore leaves agents 2 slots, enough for only one UI reviewer. A 4-core runner is in the same position.
- The fix pins `[machine] slots` at the smallest pool whose agent part holds both reviewers (12 today). The test works it out from the factory's own `slot_range` and `step_weight`, so the number isn't written twice. It keeps the core count at 1 so the test never depends on the machine's cores.
- The barrier is unchanged, so the test still fails if the two reviews stop running at the same time.

**Other tests and checks**
- I looked through the rest of both files for anything else depending on `/tmp`, the temp dir or the core count, and found nothing.
- Both files pass in full (89 tests), and ruff check and ruff format both pass on them.
- I didn't do a full-suite run myself; the round's gate runs it. Whether CI's Linux job goes green will only show once the landing pushes.
- Nothing was added to `notes.md`, and there is no `checks.md`, since the tests prove the outcome.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
$ uv run --group dev ruff check tests/test_evidence_record.py tests/test_factory_ui.py && uv run --group dev ruff format --check tests/test_evidence_record.py tests/test_factory_ui.py
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_evidence_record.py tests/test_factory_ui.py
