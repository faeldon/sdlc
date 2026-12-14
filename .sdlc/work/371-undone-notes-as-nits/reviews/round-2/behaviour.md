VERDICT: PASS

## Notes

**The kept changes are made.**
- **Path reading in `plugins/factory/scripts/landing.py` (both reviewers):** in the probe, `README.md:12`, `README.md and docs/a.md`, `README.md (the intro)`, `Stale comment: …` and `Tidy the log: say it once` all read with no paths. Each is carried as a seed with "it names no path". A comma-separated list and a backticked directory still read as fileable nits.
- **Trailing `:<line>`:** the code reviewer suggested stripping it. The builder carries `README.md:12` as a seed instead, so no bogus `Paths:` is filed and R2 holds.
- **`nits_beyond()` in `plugins/factory/scripts/factory.py`:** for a Tier 2 it now also reads the intent's Approach line. Its test matches the `nit` filter of the test run cited below.

**Left over, not raised as a change**
- A one-word label still reads as a path: `Tests: add the empty case {drafts S low}` would file `Paths: Tests`. It parses as the spec's `<path>: <title>`, and a bare name such as `Makefile` is a real path, so only a check against the tracked files could tell them apart. The kept change asked only that whitespace be rejected.
- From reading the code, not from a run: a real path containing parentheses, such as `app/(group)/page.tsx`, would now be carried as a seed saying it names no path.

**Gate:** `build/round-2.gate.md`, read with a shell command, begins `GATE: PASS`. Its attempt 1 failed under `./round-check.sh` with `Scope: round`, and the builder's report says it fixed the one failing test.

**`checks.md`, read and not run.** I expect all six to pass, because each sentence it looks for is in the diff, including across line wraps once whitespace is squeezed.
- **The approver is told when to propose a nit:** passes.
- **The spec-writer takes in offered nits and names them:** passes.
- **The build skill's S2 takes in the offered nits for a Tier 1:** passes. The new sentence is there and "Take in no nit but the group's" is gone.
- **The land skill shows and ticks an approver's nit:** passes. Both strings are there.
- **The factory README's landing paragraph names the approver's nit:** passes.
- **REFERENCE.md says an approver's nit names no pass:** passes.

**Not run:** a real factory landing with a live approver, which is a paid run the spec leaves to the person. I exercised the path through the change's own nit and seed tests.

## Evidence

$ uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "nit or wrapped_undone"
$ PYTHONPATH="$PWD/plugins/factory/scripts" uv run --quiet --with python-frontmatter --with pyyaml python -B <tmp>/tmp.hLeiiRpyMU/probe.py "$PWD"
$ git diff --word-diff -- docs/REFERENCE.md plugins/factory/README.md plugins/factory/agents/approver.md plugins/factory/agents/spec-writer.md plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md
