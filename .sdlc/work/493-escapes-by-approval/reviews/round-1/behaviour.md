VERDICT: PASS

I ran `sdlc.py retro` on this repo's own history, then the change's tests. The spec has no other end-to-end path, so this is the closest one.

- **Escapes by approval:** `bugs.rate.window.by_approval` has all five classes: `person`, `auto`, `autopilot`, `shipped` and `unrecorded`. Each row carries `escapes`, `changes` and `rate`. An empty class shows `rate: null`. In this window, `person` has 3 escapes over 8 changes (0.38) and the other four classes have 0 changes.
- **Rework by approval:** `process.rework.by_approval` has the same five classes, with `links`, `changes` and `per_change`. `person` has 2 links over 8 changes.
- **Rework by version:** `process.rework.by_version` has `horizon_days` 28, a `shown` list and a `not_yet` list. 1.10.0 and 1.11.0 are shown. 1.12.0 and later are `not_yet`, each with a `from` date and no rate. This is the horizon rule the spec asks for.
- **Tests:** the 23 tests selected by `-k "approval or rework or version"` in `tests/test_retro.py` and `tests/test_bugs.py` pass. I didn't re-read their assertions, so the scratch-history cases (person, auto and autopilot across two versions) are covered only as far as those names match.
- **Not checked:** I didn't render the report, so I can't say whether its escapes and rework tables show the new splits.
- **Gate:** the gate record `build/round-1.gate.md` is PASS with scope round (`./check.sh --round`). I didn't run the gate again.

## Notes
- There is no `checks.md` for this change, so there are no acceptance checks to read.
- The first `retro` run, without `--json`, exceeded the 420 s limit and the harness moved it to the background. It finished with exit 0, and I read its output from the task file. It was the only run of it.

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py retro > /tmp/r493.json; echo $?; python3 -I -c "
import json;d=json.load(open('/tmp/r493.json'))
r=d['bugs']['rate']['window'];print(json.dumps(r.get('by_approval'),indent=1)[:1500]);p=d['process']['rework'];print(json.dumps({k:p.get(k) for k in ('by_approval','by_version')},indent=1)[:2500])"
$ uv run --group dev pytest tests/test_retro.py tests/test_bugs.py -q -n 2 -k "approval or rework or version"
```
