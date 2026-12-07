VERDICT: PASS

## Notes

**The kept change was made.** `_through_links()` now keeps the matched text's trailing `/`, both in `factory.py` and in its copy in `scripts/factory_records.py`.

`test_a_main_checkout_through_a_symlink_is_marked` covers it with a linked path followed by a glob, a trailing `/` after `src` and after the checkout itself, and the bare checkout. It asserts the direct form first, then that both copies give the same text for the linked path. Without the `slash` suffix the linked result would be `<path-to-clone>*.py`, so the test would fail. The builder reports it did fail that way before the fix. `PATH_TOKEN_RE` is now pinned between the two copies.

**Nits from round 2, all still true:**

- NIT: tests/test_evidence_record.py:1065: only `cd` is tried as a move away; add a `pushd /opt/elsewhere` call and a `popd` call, which `CD_MOVES_RE` also names {tests S low}
- NIT: tests/test_findings.py:662: `assert not hasattr(sdlc, "EVIDENCE_EXIT_RE")` can only fail if the change is reverted; drop the line, since the behaviour assertions above it already prove the reader is gone {tests S low}
- NIT: tests/test_evidence_record.py:1078: the `else` opener in `CD_MOVES_RE` has no case of its own, since the `then cd /opt/x` in the same call already counts as a move; use `then true; else cd /opt/x` {tests S low}

**Checks:** the change folder has no `checks.md`.

**The run:**
- **Gate:** `build/round-3.gate.md` records `GATE: PASS`, `./check.sh`, exit 0, tree unchanged. Its saved tail holds only the plugin validation output, so I have no test count from it.
- **Named tests:** I ran `uv run --group dev pytest -q -p no:cacheprovider` on three tests in `tests/test_hand_gate.py`, and all 3 passed:
  - `test_a_main_checkout_through_a_symlink_is_marked`
  - `test_the_copies_are_the_factorys`
  - `test_the_placeholders_are_the_factorys`
