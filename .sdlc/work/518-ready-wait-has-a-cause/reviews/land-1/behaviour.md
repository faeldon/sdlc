VERDICT: PASS

The change does what the spec describes. I found no CHANGE, DECISION or FINDING.

## Notes

- **End-to-end path:** the spec's path is close writing `wait_depends` and `wait_handed` into `Sdlc-Lead`, then the retrospective naming them. I didn't run a close or a retrospective by hand against this repo. The closest run is the named tests, which build scratch repos, ship a factory change and check the line. They also cover the handback row written by `stage <NNN> test` and the retrospective's text. The targeted selection passed: 129 tests, on one core.
- **Gate:** I read `build/land-1.gate.md`, which records PASS for build `6b4b74e2`. I did not run the gate or the whole suite. My progress message said I would finish with a run of the gate-record build; that was wrong. I only checked the tree and HEAD.
- **Working tree:** it shows modified run records and an untracked `land-1.gate.md` under the change folder. I wrote none of them by hand.
- **Code read:** the new causes take time only from what was `rest`, after `gate` and `slot` are capped. A failed read of them drops only those two and reports the error. `ready_waits()` passes over handback rows. The only other writer of `runs/ready-waits.jsonl` is `precheck`, in `landing.py`.
- **`checks.md`, "The handback mark is documented"** (read, not run): I expect exit 0.
  - `scripts/metrics.py` holds both backticked field names (lines 158–159).
  - Both README phrases are there once whitespace is collapsed, as the check does it: one is in the file list around line 1192, the other in *What sdlc reads and writes of the factory's* around line 1727.
- **This change's own `Close` commit:** I found no sign that a handback row was written for it, as an older factory built it. It should carry `wait_depends=0` and no `wait_handed`, as the spec allows.

## Evidence

```
$ uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_factory_loop.py tests/test_modules.py -k "late or handback or handed or depend or ready_wait or ready_split or ready_causes or machine_waits or splits or split_without or wait_and_idle or from_before_the_times or stage_edits or run_records or record"
$ grep -rn "READY_CAUSES\|ready_split(\|_lead_line(\|READY_WAITS" scripts plugins/factory/scripts
$ grep -n "wait_depends\|wait_handed" scripts/metrics.py docs/REFERENCE.md
$ grep -n "handback" plugins/factory/README.md
$ git status --short; git log -1 --format='%h %s'
```
