VERDICT: PASS

The kept change is in: the `gates.mix` passage in `docs/REFERENCE.md` now matches what the code does. I ran `_mix_notes()` and `_mix_text()` on made-up gate times for each case:

| Case | `mix` | What the report line says |
|---|---|---|
| Both classes flat, shares shifted to the slower one | true | the slowdown came from the machine mix, with each window's shares |
| One class moved the same way as the total | false | each class's move, with no shares |
| No class ran in both windows | null | it can't be told whether the mix made it, with shares |

The rework touched only that document, so I didn't repeat round 2's end-to-end close and retrospective runs. The named retrospective, feature-map and local-names tests pass. I have nothing to send back.

## Notes

**`checks.md`, read but not run**
- `## The machine line is documented`: I expect exit 0. `scripts/metrics.py`'s docstring and REFERENCE's *Metrics* name `Sdlc-Machine`. *Retrospectives* names `Sdlc-Machine`, `by_class`, `gates.mix`, `core_seconds` and `cpu_per_run`.

**For the person at the landing**
- **Your two directions are not in the class hash.** It covers cores, memory and arch only, with no CPU model or OS name. This follows the answered D1 in `decisions.md`, "follow R2 over R1", which I treat as settled. There "R2" means the spec's requirement and "R1" covers your directions. Your directions are themselves numbered R1 and R2, so check that the answer says what you meant.

**Not run**
- **The suite:** `build/round-3.gate.md` records this round's gate as PASS, with scope `round`.

## Evidence

$ S=<tmp>/tmp.YnQY0th9ut; uv run --group dev python -B "$S/mix.py" "$PWD/scripts/retro.py"
$ uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core"
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py
