VERDICT: PASS

I found no Critical or Required problems. I read the diff and the build report, and I read the gate record at `build/round-1.gate.md`: the full check passed. I ran no test and did not re-run the gate.

## Notes
- Every requirement has code and a test that fails without it. The builder broke each one on purpose in the report.
  - `split()` seats `BROWSER_FILES` on shard 1 and counts its weight there. `test_the_browser_file_rides_shard_one` and `test_the_browser_file_still_weighs_on_its_shard` cover it.
  - `shard_command()` sets `SDLC_BROWSER=required` on every shard, replacing a caller's value. `test_every_shard_requires_the_browser` covers it.
  - The `chromium` fixture's missing-Chromium and missing-library cases go through `_missing()`. It fails under `required` and skips otherwise, with the same reason text. `test_a_missing_browser_fails_where_it_is_required` covers it.
  - The `gate.yml` install step is shell-guarded with no `if:` key and keeps its 4-minute timeout. `test_only_shard_one_installs_chromium_in_the_shell` and the updated `STEP_NAMES` cover it.
- `test_every_browser_file_is_pinned` makes a browser test added in another file fail the suite rather than skip on a runner.
- The step now has a `name:`, so `verdict()` and `GATE_STEPS` still read it as before. Naming it `playwright install` does not trip the `UNKNOWN STEP` log parsing, which only matches `GATE_STEPS` names.
- The builder's two defaults, D1 (no `SDLC_BROWSER: required` in `check.yml`) and D2 (no starting weight for the install on shard 1), both stay inside the Approach. I have no objection to either.
- The change's own remote gates fall back to local until the person copies this `gate.yml` to the mirror's `main`. The builder's report says so and names the by-hand `./check.sh --remote` proof afterwards.
- NIT: tests/test_remote_gate.py:609: `BROWSER_MARK` only matches a decorator or a `pytestmark` line. A `pytest.param(..., marks=pytest.mark.browser)` in another file would not be caught. {tests S low}
