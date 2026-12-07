VERDICT: PASS

## Notes

**The change kept last round is done.** `tests/test_archive.py` now has `test_a_spec_writers_drift_ignores_a_hand_mark`. It sets up `runs/spec-draft.md` with R2 edited and a spec-writer `runs/costs.jsonl` row. It then writes an `approved=` text with R1 edited and marks it through `mark-spec`, using the `_tier2_shipped` helper. The test expects `model=model-s … drift=2 drift_reqs=1 drift_ids=R2`. If the guard `if counts and counts.get("writer"): return counts` were removed, drift would be measured against the marked blob and give `drift_ids=R1`, so the test would fail. That is what was asked. I ran this one test in the foreground and it passed.

**Security:** the rework changes only one test file. It adds no trust boundary, input path, secret, dependency or destructive operation. The test sets `HOME` to a folder under `tmp_path`, so the user's real home isn't read. The code paths I passed in earlier rounds haven't changed: `mark-spec` refuses a branch that isn't the change's own, and writes an unreferenced local blob with `hash-object -w -- <rel>`. The `--` and the path built by the repo mean nothing can be injected as an option.

**Gate:** `build/round-4.gate.md` shows `./check.sh` passing on its first attempt (exit 0), with the tree unchanged.

- NIT: scripts/sdlc.py:2575: `git hash-object -w` follows a `spec.md` that is a symlink, so it stores the target's content as a local, unreferenced blob. It's harmless, since the blob is never pushed and its text never leaves the counts, but `mark-spec` could refuse a symlinked `spec.md` {robustness S low}
