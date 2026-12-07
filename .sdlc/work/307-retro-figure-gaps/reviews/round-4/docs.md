VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1927: "read from the change's branch alone" no longer covers a hand spec's drift, whose approved blob comes from the local object store, so a clone without it gets no drift {docs S low}
- NIT: docs/REFERENCE.md:1953: "It gets `requirements` and `model` alone, the run's own fields when…, and `drift`…" says "alone" and then adds fields; "It gets `requirements` and `model`, plus the run's own fields when…" reads straight (`scripts/metrics.py`'s docstring has the same wording) {docs S low}

The first nit's sentence is now at line 1949.

**Done well:** the new `test_a_spec_writers_drift_ignores_a_hand_mark` changes R2 in the spec-writer's draft and R1 in the marked text. Its expected `drift_ids=R2` therefore shows which text close measured against, which matches what `docs/REFERENCE.md` says about drift. The rework changed no doc and made none false.

**Read:** `decisions.md`, `git status`, and the diff of `tests/test_archive.py`, `docs/REFERENCE.md` and `scripts/metrics.py`. I also grepped the four named docs and `scripts/metrics.py` for the hand-spec wording. I did not reread the docs earlier rounds passed, and I ran no tests or gate.
