VERDICT: CHANGES

- CHANGE: [correctness] scripts/sdlc.py:15616-15621: `cmd_readiness()` reports `git.base` as missing and required whenever `trunk_refusal()` returns anything. That includes a non-null base whose branch doesn't exist locally (`base branch 'x' doesn't exist here`), and a repo with no commits yet. Setup's Step 2 asks only when `git.base` is null (`unset` or `refused: …`). So `complete` stays false and setup reruns, with nothing it asks or can fix. Narrow the item to the cases setup can fix: `not cfg["git"]["base"]`, which covers `unset` and `refused`. A base that is set but absent should be `ok` or `warn` and not required. The other option is to extend Step 2 to ask for that case too, and pin it with a test. Add a test with a configured but nonexistent base branch, and one for a repo with no commits, to show `complete` still holds where setup can't help.

## Notes
- NIT: docs/CONTRIBUTING.md:609: the `land_facts` bullet's "A `base` the host doesn't have yet…" line wasn't re-wrapped and runs past the file's width {style S low}
- NIT: scripts/trackers/github.py:411: the `land_facts` docstring wraps awkwardly after the edit ("A `base` GitHub" alone on a line) {style S low}
- The paging stops on a short page or on `enough` authors, and `capped` is set only at the page cap. This matches the Outcome.
- `there()` for verdicts compares against the newest member verdict, and the `why` normalisation matches how `verdicts()` joins lines. D1 (any matching notes comment counts as posted) is a sensible default and is recorded.
- I read the gate record, which passed, and the diff. I ran no tests.
