VERDICT: PASS

## Notes

Both changes kept from last round are made, and each has a test that would fail without it:

- **`cd` to the main checkout from a worktree:** `_stayed()` now gets only the session's own marked path. `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied` runs both call shapes in a real worktree and expects `CITED_NEVER_RAN` for each. With the bare mark back in the set, both would be accepted and the test would fail.
- **Main checkout through a symlink:** `_through_links()` is in both copies. `test_a_main_checkout_through_a_symlink_is_marked` now uses the resolved root from `repo_root()` as well as a linked one. It checks that both copies agree and that a neighbouring path stays unmarked. `PATH_TOKEN_RE` is pinned across the two copies.

The nit handed to the builder is done: a session that `cd`s home before the cited `cd` is now tried in the main checkout and in a worktree. My round-1 nit about `_linked_main()`'s fallback no longer applies, because that function is gone.

- **Checks:** there is no `checks.md`, and none is needed.
- **Gate:** `build/round-2.gate.md` says `GATE: PASS` (`./check.sh`, exit 0, tree unchanged). Its recorded tail doesn't include the pytest count.
- **Tests I ran, in the foreground:** 6 passed. They were the three `cd` tests in `tests/test_evidence_record.py`, plus `test_a_main_checkout_through_a_symlink_is_marked`, `test_the_copies_are_the_factorys` and `test_the_placeholders_are_the_factorys` in `tests/test_hand_gate.py`.

- NIT: tests/test_evidence_record.py:1065: only `cd` is tried as a move away; add a `pushd /opt/elsewhere` call and a `popd` call, which `CD_MOVES_RE` also names {tests S low}
- NIT: tests/test_findings.py:662: `assert not hasattr(sdlc, "EVIDENCE_EXIT_RE")` can only fail if the change is reverted; drop the line, since the behaviour assertions above it already prove the reader is gone {tests S low}
- NIT: tests/test_evidence_record.py:1078: the `else` opener in `CD_MOVES_RE` has no case of its own, since the `then cd /opt/x` in the same call already counts as a move; use `then true; else cd /opt/x` {tests S low}
