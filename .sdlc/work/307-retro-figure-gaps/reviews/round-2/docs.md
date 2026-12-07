VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1927: "read from the change's branch alone" no longer covers a hand spec's drift, whose approved blob comes from the local object store, so a clone without it gets no drift {docs S low}
- NIT: docs/REFERENCE.md:1939: `drift` is defined only against `runs/spec-draft.md`; adding "(a hand spec's: the `spec_hash:` blob)" would make the definition complete on its own {docs S low}

**Kept change from last round:** it was made. `docs/REFERENCE.md` now separates a hand spec the factory never built from one it built, and the `scripts/metrics.py` docstring says the same. Both match the code:
- `factory_records.spec_counts()` returns None only when there is no draft, spec-writer session or `decision.md`, and only then do close and `spec_view()` fall back to `hand_spec_counts()`.
- With a decision and no draft, `spec_line()` writes `model=hand` and the run's fields, with no drift.

**The `_exits()` rework:** a statement that is itself a definition now never counts as an exit. The `read_on` paragraph in `REFERENCE.md` ("before any exit") still holds, so it needs no edit.

**Done well:** the corrected sentence states both hand-spec cases outright and keeps the `mark-spec` refusals and the pruned-blob behaviour right after it.

**Read:**
- The diffs of `docs/REFERENCE.md`, `scripts/metrics.py`, `scripts/retro.py`, `scripts/factory_records.py`, `scripts/closing.py` and `scripts/sdlc.py`.
- `spec_counts()` and `spec_line()`.
- A grep of `docs/REFERENCE.md` for the two nit lines.

I did not reread `AGENTS.md` outside what was already in context, or `README.md` and `docs/CONTRIBUTING.md`. This round covers the reworked paths and the kept change only.
