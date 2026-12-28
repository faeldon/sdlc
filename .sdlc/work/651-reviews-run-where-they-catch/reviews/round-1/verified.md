- KEPT: security: C1: plugins/factory/scripts/factory.py:16091: `record_ui_left_out()` merges an existing `round-<N>.left-out.md` without checking the ledger vouches for it, and `left_out_of()` doesn't limit roles to `UI_REVIEWERS`. A forged `LEFT-OUT: code` line therefore gets vouched and removes that reviewer from the expected set.
- KEPT: security: C2: plugins/factory/scripts/factory.py:16067: `shots_left_out()` trusts the unvouched base set and a round set that `shots()` reuses, with no reshoot, once a `shots.json` with `problem: null` and the PNGs exist. A builder can plant both files and have the ui or ux review skipped, with a vouched record.
- KEPT: docs: C3: plugins/factory/README.md:~1408: the records list has no entry for the vouched `build/round-<N>.left-out.md`. The file is described only in prose at line 1351.
- KEPT: docs: C4: plugins/factory/README.md:1995: "The test reviewer stays out of a Tier 1's light rounds" contradicts the new bullet at line 1992, "The light depth runs no test reviewer". The reason it gives, that a Tier 1 has no numbered requirements, is now moot.

## Notes
I ran nothing. I read `factory.py` around lines 6398, 12243, 15963–15985 and 16018–16115, and the README's records list and rationale bullets. I did not re-run the scratch reproductions in C1 and C2. The code matches both descriptions:
- **C1:** `record_ui_left_out()` never calls `_unvouched_refusal()` and `left_out_of()` has no role filter.
- **C2:** `shots()` returns early on a `problem: null` record when the PNGs exist, and `shots_left_out()` compares only against files in `base_shots_dir()`, which no ledger vouches for.
