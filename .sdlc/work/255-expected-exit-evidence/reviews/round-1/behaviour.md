VERDICT: PASS

The change does what the intent says. The tests for the evidence check and the module pins pass, and the gate record is green.

- A leading `! ` on a cited command, or on a cited part of a chained one, now expects a non-zero exit. It matches the record's run of the command whether the builder ran it bare or negated.
- A bare run that exited 1 passes. A run that exited 0 fails with "its last run exited 0, where `!` expects a non-zero exit". A citation the session never ran still fails, `!` or not.
- The reviewer roles are unchanged, because `RUNS_THE_CHANGE` still lets their non-zero exits stand.
- Both briefs (`builder.md`, `resolver.md`) now carry the `! git grep -n "<old name>" -- docs` instruction.
- The nits taken in are covered. Item parsing now ends at a heading of any level, with a test in `tests/test_factory_loop.py`. The repeated-nit path lookup is also reworked.

## Notes

- `checks.md` does not exist for this Tier 1 change, so there are no acceptance checks to read.
- I did not run the whole suite. I cite the gate's record for it: green, `./check.sh` exit 0.
- I ran only `tests/test_evidence_record.py` (27 passed) and `tests/test_modules.py` (58 passed), the second for the pinned copies in `factory_records.py`.
- I did not rerun the new heading test in `tests/test_factory_loop.py` myself. I read it and it looks right.
- The intent's open question about an `expect: <n>` note is not built. `!` alone covers the intent's Outcome, so this is not a failure.

## Evidence

$ cat .sdlc/work/255-expected-exit-evidence/build/round-1.gate.md
$ uv run --group dev pytest tests/test_evidence_record.py -q -p no:cacheprovider
$ uv run --group dev pytest tests/test_modules.py -q -p no:cacheprovider
