VERDICT: PASS

## Notes
- The five test files named in the spec's Verification section pass: 749 tests, covering R1–R10 and the existing `Sdlc-Rework`, `Sdlc-Runtime` and feature-map tests.
- The gate's record for round 2, `build/round-2.gate.md`, is green. I did not run the gate again.
- `retro` run from this worktree prints a `spec` block with `n: 2`, `from_history: 2` and empty `missing_because`.
  - `by_tier`, `by_band` and `by_model` are all present. Each figure carries its own `n`, and `where` is present.
  - The model is `opus`, not `hand`.
  - Drift is 0 for both changes, so the intent's 15-line case did not show.
  - The retro window holds only two Tier 2 changes, since the last retrospective. Whether older changes show drift above 0 rests on the unit tests (`test_history_gives_what_close_would_have`), not on this run.
- I did not run `retro --report`. The *Specs* paragraph is covered by `test_the_report_shows_spec_figures`, which passed.
- `retro` wrote nothing: `git status --short` printed nothing.
- `checks.md` does not exist in the change folder, so there is nothing to read.

## Evidence
$ uv run --group dev pytest -q -n auto tests/test_metrics.py tests/test_modules.py tests/test_archive.py tests/test_retro.py tests/test_feature_map.py 2>&1 | tail -5; echo "exit: $?"
749 passed in 70.19s (0:01:10)
exit: 0

$ uv run --quiet --script scripts/sdlc.py retro > /tmp/r240.json 2>/tmp/r240.err; echo "exit: $?"
(JSON, 163222 bytes; its `spec` block: n 2, from_history 2, by_model opus, by_band 11-20 and 21+, shares 0.0)
exit: 0

$ python3 -c "import json;d=json.load(open('/tmp/r240.json'));print(json.dumps(d.get('spec'),indent=1)[:2500])"; echo "exit: $?"
(the `spec` block summarised above)
exit: 0

$ git status --short | head
(no output)
exit: 0

$ git diff 7ba2b4d0f833e21c350f333b4b2ce08e5116943c...HEAD --stat
49 files changed, 2317 insertions(+), 6 deletions(-)
exit: 0

$ tail -15 .sdlc/work/240-spec-failure-metrics/build/round-2.gate.md
✔ Validation passed
exit: 0
