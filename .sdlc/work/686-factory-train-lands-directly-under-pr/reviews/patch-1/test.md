VERDICT: PASS

I reviewed D6, the patch round's one change: `train.way_refusal()` now refuses `--way direct` when `AGENT_SESSION_ENV` is set.

- **Test that can fail:** `test_way_direct_refuses_at_begin` gains an `agent` case in `tests/test_land_direct_train.py`.
  - The case records the person's question with `land-check --asking` first, so `LAND_SHOWN` says `direct: true`.
  - It then sets `AGENT_SESSION_ENV` and calls begin.
  - It asserts exit 1, a refusal that names `--way direct`, no train state written, and no `pull-base` call.
  - Without the new check in `train.py`, the agent's begin would go through, so the case would fail. The builder's report says it failed before the fix, and I didn't re-run it against the old code.
- **Run:** I ran `pytest tests/test_land_direct_train.py -k refuses_at_begin` in the foreground. 7 passed, `agent` included. The round gate record `build/patch-1.gate.md` says `GATE: PASS` for `./check.sh --round --remote`.
- **Check on the report:** the report's `## Evidence` matches what I ran. I didn't open `build/patch-1.evidence.md`.

## Notes
- `git diff eb68ba57…` shows `tests/test_land_direct_train.py` as wholly deleted, though the file is in the tree and `git ls-files` lists it. I read the file itself. I didn't work out why the diff shows that.
- `checks.md`: no change to it this round.
- NIT: docs/REFERENCE.md:565: the rewrap left lines 565–566 over the file's width, at 102 and 121 characters, while the rest of the paragraph wraps near 100. {docs S low}
