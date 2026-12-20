VERDICT: PASS

The change does what the spec asks. The first landing commit at `stage: test` now writes a vouched `build/patch-<k>.amended` record for each done patch round and names the round in its message. The train's reading is untouched, as the spec requires.

- **R1 and R2:** `_land_step()` calls `_patch_plan()` right after `_ship_args()` and before the first write, so a round that won't read refuses before anything is written. It then writes each record, vouched first, before `_record_land("ship")`, so ship stages the folder with the record in it. `land_message()` adds the `Patched (patch-k)` paragraphs from `patch_amended()`, just before the trailers, where `_amend_patch()` puts them.
- **R3:** the record is vouched, so `patch_unamended()` comes back empty and the train's next reading names `stack`.
- **R4:** a refused commit leaves the vouched records in place. The message is built from those records alone, so a rerun writes it again with the paragraph once.
- **R5:** `_amend_patch()` takes its reading from the shared `_patch_item()`, so it behaves as before for a put-back change.
- **R6:** the README names the first-commit patch, and its `build/patch-<k>.amended` file-list entry is updated.
- **Tests and gate:** all three new tests exist (`test_land.py` ×2, `test_train.py` ×1). The gate record `build/round-1.gate.md` is PASS.

## Notes
- NIT: plugins/factory/scripts/landing.py:2194: `land_message()` skips a patch round whose ask record won't read without saying so (`if k in asks`). That is safe, because `_patch_plan()` already refuses on an unreadable ask, but a comment would say why the skip can't hide a missing paragraph. {docs S low}
- Done well: the reading half (`_patch_item()`) is shared between the first landing and the put-back amend, so the two paths take the same paths and wording from one place. All refusals come before the first write.
- I ran no tests. I read the diff, the spec and the gate record only.
