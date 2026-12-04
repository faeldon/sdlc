VERDICT: PASS

The change does what the spec says on the paths I ran. I found no failing check and no CHANGE.

## Notes
- The gate's record, `build/round-1.gate.md`, ends in `✔ Validation passed`. The plugin-directory icon notice above it is advisory and does not change the result.
- I ran the four test files this change touches: `test_ship_ledger.py`, `test_preflight.py`, `test_modules.py` and `test_skills.py`. All 666 tests passed. They cover R1–R12: the open-ledger reader, the `assumed.md` branch, the blocking-line refusal, the question clause and `--changed`, the preview block, `ship --confirmed` ticking exactly as the landing does, and the pinned copies.
- End to end in a scratch folder, I fed `open_ledger` a ledger with one open default (with `OPTION` and `WHY` lines) and one open blocking line. It returned the default as `assumed`, with its options and why. It returned the blocking line as `blocking`, and it raised a problem naming the line and saying the yes can't answer it. This matches R1 and R3.
- There is no `checks.md` in the change folder, so there were no acceptance checks to read.
- I did not run the paid `run-cases` for ship, since the spec leaves that to the person. I also did not run a full `/sdlc:ship` in a scratch host. The tests cover that path.

## Evidence
$ tail -8 .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.gate.md
$ git diff --stat 6dbcb5bcd570fa26e2d68fe0d1d6884761b552c3...HEAD
$ uv run --group dev pytest tests/test_ship_ledger.py tests/test_preflight.py tests/test_modules.py tests/test_skills.py -q -n auto
$ d=$(mktemp -d) && mkdir -p $d/f && printf '%s\n' '- [ ] D1 (builder, default): pick x?' '  - OPTION: a — first' '  - WHY: simple' '- [ ] D2 (builder, blocking): q?' > $d/f/decisions.md && uv run --quiet --script scripts/sdlc.py --help >/dev/null; python3 -I -c "
import importlib.util,sys,pathlib
s=importlib.util.spec_from_file_location('fr','scripts/factory_records.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
print(m.open_ledger(pathlib.Path(sys.argv[1])))" $d/f
