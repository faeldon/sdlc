VERDICT: PASS

The background `retro` run finished with exit 0 and its `spec` block matches the report I already checked. It shows 2 Tier 2 changes, both from history, none missing. `where` counts are all 0 of 2, and groups are given by tier, by requirement band (11-20 and 21+) and by model. The nulls and per-figure `n` look as R9 describes.

My earlier notes stand. The `retro` JSON read I had left unread is now read.

## Notes
- **Gate:** `build/round-1.gate.md` records `GATE: PASS`, `Exit: 0`. I did not run the gate again.
- **Named tests:** 36 passed from the spec-related tests in `test_metrics`, `test_modules`, `test_archive` and `test_retro`.
- **`checks.md`:** it does not exist for this change, so there were no acceptance checks to read.
- **`decisions.md`:** D1 and D2 are builder defaults, unanswered. They are not failures, so I raised nothing.
- **Not seen on real history:** every figure reads 0, so I did not see a non-zero build failure or a close-written trailer on real history. The fixture tests cover those.

## Evidence
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_metrics.py tests/test_modules.py tests/test_archive.py tests/test_retro.py -k "spec or reconsider or shared_name or history_gives" 2>&1 | tail -15; echo "exit: $?"
36 passed, 703 deselected in 89.04s (0:01:29)
exit: 0

$ uv run --quiet --script scripts/sdlc.py retro --report 2>&1 | grep -n -i -A25 "Specs" | head -60; echo "exit: $?"
162:Specs: 2 Tier 2 changes, 2 of them from history; 0 missing.
164:- Where they failed: at the yes 0, in the build 0, after the yes 0, of 2.
168:| opus | 2 | 0 (2) | 0 (2) | 0 (2) | 0 (2) | 0 (2) | 0 (2) |
172:| 11-20 | 1 | 0 (1) | 0 (1) | 0 (1) | 0 (1) | 0 (1) | 0 (1) |
173:| 21+ | 1 | 0 (1) | 0 (1) | 0 (1) | 0 (1) | 0 (1) | 0 (1) |
exit: 0

$ uv run --quiet --script scripts/sdlc.py retro 2>&1 | python3 -c "import sys,json;d=json.load(sys.stdin);print(json.dumps(d.get('spec'),indent=1)[:1800])"; echo "exit: $?"
{ "n": 2, "from_history": 2, "missing_because": {}, "where": {"at_yes": 0, "in_build": 0, "after_yes": 0, "n": 2}, "by_tier": {"2": {"n": 2, ...}}, "by_band": {"11-20": {"n": 1, ...}, ...} }
exit: 0

$ head -8 .sdlc/work/240-spec-failure-metrics/build/round-1.gate.md
GATE: PASS
Verdict: PASS
Command: ./check.sh
Build: 8b1c247e2877865c
Exit: 0
exit: 0

$ cat .sdlc/work/240-spec-failure-metrics/checks.md
[bat error]: 'checks.md': No such file or directory (os error 2)
exit: 1
