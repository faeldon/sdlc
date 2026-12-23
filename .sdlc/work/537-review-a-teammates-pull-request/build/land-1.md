I resolved both conflicts in `AGENTS.md`, the only file I edited, and kept what both sides added. The tests I ran passed (1393, 1 skipped). I didn't do a full-suite run.

**`AGENTS.md`**

1. **Landing through a pull request.** Both sides rewrote the same sentences.
   - From this change (537): "The plugin never merges one, and close never approves or reviews one: only `/sdlc:review-pr` posts a review…". This replaces the older "never merges or approves one", which is no longer true under its spec.
   - From the base: the sentences on folding a teammate's fixup commits into the change's commit (`_read_fixups()`, `_folded()`, and what is refused). They now follow 537's sentence.
   - The rest of the paragraph said the same on both sides and appears once.
2. **The list of skills that write.** I kept `review-pr` from 537 and `instruct` from the base's factory list.
3. **Size fix, outside the conflict markers.** The first test run failed because the merged `## Architecture` section was 403 lines, over the limit of 400 that `tests/test_feature_map.py` enforces. I re-wrapped the *Updates* paragraph without changing any words, which brings it to the limit exactly. The next change that adds a line to that section will need to tighten something.

Nothing from either side was dropped, and I noticed nothing else to report.

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_pull_review.py tests/test_pull_request.py
$ ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md
```
