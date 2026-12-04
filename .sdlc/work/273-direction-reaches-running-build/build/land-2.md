I re-recorded one saved prompt copy, `tests/prompts/decided-version.txt`, and `tests/test_prompts.py` now passes in full (92 tests). It was the only stale copy: that file had 91 passing and only this case failing.

The `decided-version` case came from the base branch, and its copy was saved before R7 added this sentence to the `decided` prompt: "Every other ticked line in decisions.md is settled: build on it, never raise it again." I re-recorded it with `SDLC_RECORD_PROMPTS=1`, limited to that one case. The copy now differs only by that sentence, after `Continue.`. The `decided-builder` and `decided-other` copies were already re-recorded in the gate-fix round, so I left them alone. I ran no git command and edited nothing else.

## Evidence

$ SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "recorded_copy and decided-version"
$ uv run --group dev pytest -q -n 6 tests/test_prompts.py
