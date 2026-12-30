VERDICT: PASS

I found no Critical or Required findings. Each of R1–R17 has code, and each has a test that fails without it or a `checks.md` check.

## Notes

- NIT: plugins/factory/scripts/landing.py:`_direct_closed`: when a close fails for a reason that has nothing to do with the remote (a dirty worktree, say) and close has no record, the stop message still says "Nothing landed: run `git pull --ff-only`". The pull is only the way on after a lost race. Wording it as "if close named a moved base, pull first" would be more accurate. {docs S low}

**Done well:**
- **Shared offer reading.** `direct_reading()` is shared by close `--check` and pr-check, so the two cannot disagree. The factory makes no network call of its own.
- **No fallback to a proposal.** A direct train stops rather than proposing a change it was approved to land directly (`_direct_close()`).
- **Marked changes are left to close.** A marked change is handed to close's own record: `_direct_resume()` settles it on a rerun, and `--stop` and `--eject` leave it alone.
- **Plain `yes` unchanged.** `land-check`'s output keeps today's keys unless pr-check gave a `direct` part.
- **Break proofs.** The builder's report lists one break per requirement, each turning its test red.

**Ran:**
- I ran `tests/test_land_direct_train.py` and 30 passed.
- I read the gate record, `build/round-1.gate.md`, which says `GATE: PASS`.
- I did not run the whole suite and did not run any `checks.md` section.
