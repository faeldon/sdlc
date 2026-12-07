- KEPT: behaviour: C1: plugins/factory/scripts/factory.py:4385 and its copy in scripts/factory_records.py: `_through_links()` drops a linked path's trailing `/`, so `<link>/repo/*.py` is recorded as `<path-to-clone>*.py` while the direct path gives `<path-to-clone>/*.py`. Keep the trailing `/` in both copies and test a linked path followed by a glob.

## Notes

- I ran `_through_links()` after `_marked()` from `scripts/factory_records.py` in the foreground, using the existing `/tmp` → `/private/tmp` symlink, with no files written:
  - `ls /tmp/*.py` gave `ls <path-to-clone>*.py`.
  - `ls /tmp/src/` gave `ls <path-to-clone>/src`.
  - `ls /private/tmp/*.py` gave `ls <path-to-clone>/*.py`.
- I didn't run the `factory.py` copy; by reading the diff, its code is the same.
- The defect is in code this change adds, and it breaks outcome 2: a linked path should be marked the same as a direct one.
- `test_a_main_checkout_through_a_symlink_is_marked` only follows linked paths with a file name (`/x`, `/z`), so it doesn't cover this case.
- The round 2 gate record reads `GATE: PASS`. I didn't run the gate.
- I didn't run the evidence check end to end. The refusal of the citation follows from the two recorded forms differing.
