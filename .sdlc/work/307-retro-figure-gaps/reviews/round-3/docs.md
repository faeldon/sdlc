VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1927: "read from the change's branch alone" no longer covers a hand spec's drift, whose approved blob comes from the local object store, so a clone without it gets no drift {docs S low}
- NIT: docs/REFERENCE.md:1953: "It gets `requirements` and `model` alone, the run's own fields when…, and `drift`…" says "alone" and then adds fields; "It gets `requirements` and `model`, plus the run's own fields when…" reads straight (`scripts/metrics.py`'s docstring has the same wording) {docs S low}

The first nit's sentence is now at line 1949; I kept its text as raised in round 2. My other round 2 nit is fixed: the `drift` definition now names the `spec_hash:` blob.

**Done well**
- The `Sdlc-Spec` entry in `docs/REFERENCE.md` now matches the code for a hand spec the factory built. `with_hand_spec()` adds drift whenever there is no spec-writer, and `spec_line()` keeps the run's `untestable`, `escalations` and `restarts` fields.
- The retrospective's `spec` paragraph now says that rows read from history include a hand spec's drift.
- The `with_hand_spec()` docstring states the fallback rule once, and close and `spec_view()` point to it.

**Read**
- `intent.md` was not reopened this round. I read `spec.md`, `decisions.md`, `notes.md`, `decision-1.md`, `build/round-3.md`, the round 3 file list and the gate record (PASS).
- I read the diffs of `docs/REFERENCE.md`, `scripts/closing.py`, `scripts/metrics.py`, `scripts/sdlc.py`, `scripts/factory_records.py` and `scripts/retro.py`. I also read `spec_counts()` and `spec_line()`.
- I searched `README.md`, `docs/CONTRIBUTING.md`, `AGENTS.md` and `docs/FEATURES.md` for `spec_hash`, `mark-spec` and `Sdlc-Spec`. Nothing there is made false by the rework.
- I did not review the reworked test files, since they make no doc claim.
