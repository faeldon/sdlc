VERDICT: PASS

## Notes

**checks.md:** the change folder has none, so there is no acceptance check to predict.

**Kept change (the spec-writer guard in `with_hand_spec()`):** it's made. `test_a_spec_writers_drift_ignores_a_hand_mark` passes against the code as it stands. In a scratch copy with the `writer` guard removed it fails, reporting `drift_ids=R1` (the marked blob) instead of `R2` (the spec-writer's draft). The other spec-line tests I ran beside it pass too.

**What the rework changed:** comparing the round 3 and round 4 file hashes, only `tests/test_archive.py` differs among the listed files. No production code moved, so I didn't rerun round 3's end-to-end path (`mark-spec`, `ship`, `close`, `retro`); its result still applies.

**Whole suite:** `build/round-4.gate.md` reads PASS.

**Not run:** the paid `run-cases` for the `spec` skill's case, which is the person's to run.

## Evidence

$ uv run --group dev pytest -q tests/test_archive.py::test_a_spec_writers_drift_ignores_a_hand_mark tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift tests/test_archive.py::test_a_hand_spec_without_its_approved_text_has_no_drift tests/test_archive.py::test_close_writes_the_spec_line
$ diff .sdlc/work/307-retro-figure-gaps/build/round-3.files .sdlc/work/307-retro-figure-gaps/build/round-4.files
$ S=$(mktemp -d) && mkdir "$S/copy" && cp -R scripts tests templates defaults guide .claude-plugin pyproject.toml uv.lock "$S/copy/" && python3 -c "import pathlib,sys; p=pathlib.Path(sys.argv[1]); t=p.read_text(); g='    if counts and counts.get(\"writer\"):\n        return counts\n'; assert t.count(g)==1; p.write_text(t.replace(g,''))" "$S/copy/scripts/sdlc.py" && cd "$S/copy" && uv run --group dev pytest -q -p no:cacheprovider tests/test_archive.py::test_a_spec_writers_drift_ignores_a_hand_mark
