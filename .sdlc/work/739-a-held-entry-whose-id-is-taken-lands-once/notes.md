# Notes

- [x] `land_record.py` (around line 422) keeps its own copy of the held-entry rename a record's → nit: 2026-12-31-9
  landing does (`next_entry_ids()` per clash, the one-pass regex). `closing._renamed()` now holds
  that pass for a change's close; the record's could call it rather than repeat it.
- [x] `test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed` covers the pull request's finish → dropped: R4's test proves the local close records the id and the plan that reads it is shared, so the gap is covered and a local-close test of the freed-id rerun couldn't be built.
  alone: stopping a local close after its post, one write at a time, never gets past the archive's
  write. R4's test proves the local close records the id, and the plan that reads it is shared.
