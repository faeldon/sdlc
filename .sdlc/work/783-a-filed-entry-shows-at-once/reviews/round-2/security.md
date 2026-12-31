VERDICT: PASS

## Notes

The rework adds no Critical or High finding. I found no new trust boundary. The direct reads still go to the configured repo's GitHub issues, and `wrote` is still the register's own cache file in the git common dir. The same user owns both.

**What changed in round 2, and how I judged it.**
- **The direction you gave (R1) is done.** At save time, `fresh()` drops an issue from `wrote` once the listing agrees with the direct read: the issue is open with the same content, or closed and absent from the listing (`register_github.py:221-238`). An issue written again during the read keeps its newer timestamp (`agreed.get(n) != at`). `_touched()` records times to the microsecond, so a write made during a read stays to be read again. Two new tests cover this.
- **The direct read still can't widen the register.** An issue the listing lacks is kept only if it carries a kind label or `RETIRED_LABEL`, the listing's own `--label` scope. `view()` still shows only `OPEN` issues.
- **Tampering with the cache file.** The numbers in `wrote` still reach `gh` only through `tracker.issue()`, which applies `str(int(number))` before an argument-list `gh issue view` call. No shell runs, so there is no injection path.
- **Availability.** The unbounded re-reading I flagged last round as a nit is now bounded by R1: an issue is read only until the listing catches up. I'm not raising that nit again.
- **Safe failure.** `give_back()` now records its write and refreshes as `adopt()` does. A `fresh()` that fails after a write is suppressed, so the write still counts as done. The save after a failed listing keeps `wrote`.

**Still true from round 1.** `_wrote()` still uses `n.isdigit()`, now at line 250. I checked that `'²'.isdigit()` is `True` and `'²'.isascii()` is `False`. A damaged key therefore reaches `int(number)` at line 221 and raises a `ValueError` that escapes `fresh()`. Only someone editing the user's own cache file by hand can trigger it, so it is a robustness nit, not a security issue.

- NIT: scripts/register_github.py:236: `_wrote()` filters keys with `str.isdigit()`, which accepts digits such as `'²'` that `int()` rejects, so a damaged copy's `wrote` raises `ValueError` out of `fresh()` instead of being read as none. Use `n.isascii() and n.isdigit()`, or a `\d+` match under `re.ASCII` {robustness S med}

**Info.**
- A malformed `gh issue view` answer with no `number` would put a `None` key into `listed`, and `sorted(listed)` would then raise `TypeError`. `gh` always returns a number, so this can't happen in practice.
- `_touched()` still loads, merges and saves without a lock. As noted last round, the worst case is the lag behaviour from before this change, not a security problem.

**What I checked.** I read `intent.md` and `decisions.md` (R1), my round-1 review, and the round-2 diff of `scripts/register_github.py`, `docs/REFERENCE.md`, `tests/fake_gh.py` (a new `FAKE_GH_FAIL=view` mode) and the names of the new tests. In the GitHub tracker I read `issue()`, `holders()` and `_holder()`. The gate record `build/round-2.gate.md` shows `GATE: PASS`, round scope, exit 0. Its output stayed with the session that ran it, so it has no test count. The only thing I ran besides reading and git commands was a one-line Python check of `isdigit` and `isascii` on `'²'`.
