VERDICT: PASS

The change does what the spec describes. I found no CHANGE or DECISION.

## Notes

- **Targeted tests:** the selection covers metrics, retro, archive and the factory loop. It passed: 33 tests in 6.58s, with `-n 2` to stay inside my share of the machine. The full suite's result is the gate record for round 1 (`build/round-1.gate.md`), which I read and did not rerun.
- **Trailer contract:** `scripts/metrics.py` names `wait_depends` (a `depends_on:` change not yet closed, to its `Close` commit) and `wait_handed` (the time since the latest handback). The docstring says a `Close` commit from before 518 reads as unsplit for both, as `wait_pool` and `wait_memory` did.
- **README:** the factory README lists the handback row (`runs/ready-waits.jsonl`, lines 1163–1165). *What sdlc reads and writes of the factory's* names it too (line 1679, `run_records.handbacks()`, 518). The README wraps these phrases across lines, so my raw grep for the one-line form `rows, and a handback row, {"mark": "handback"` found 0 matches. The checks.md check normalises whitespace first, so the wrapping doesn't affect it.
- **checks.md:** it has one section, "The handback mark is documented". I read it and did not run it. Its `grep -qF` for both fields in `metrics.py` should pass, since lines 158–159 hold them. The two README phrases should also pass once whitespace is collapsed: the "rows, and a handback row, {"mark": "handback"" text spans lines 1163–1164, and "rows and its handback row, which close reads" spans lines 1678–1679. I expect exit 0.
- **End-to-end path:** I did not run a real close. The spec's path is close's `measure` writing `wait_depends` and `wait_handed` into `Sdlc-Lead`, and the retro showing them. The tests in `tests/test_archive.py`, `tests/test_metrics.py`, `tests/test_retro.py` and `tests/test_factory_loop.py` cover that path, and they passed.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_metrics.py tests/test_retro.py -k "late or handback or depends or handed" tests/test_archive.py tests/test_factory_loop.py
$ grep -n 'wait_depends\|wait_handed' scripts/metrics.py
$ grep -c 'rows, and a handback row, {"mark": "handback"' plugins/factory/README.md; grep -c 'handback row' plugins/factory/README.md; cat .sdlc/work/518-ready-wait-has-a-cause/checks.md; git status --short | head
$ grep -n -B1 -A1 'handback' plugins/factory/README.md
```
