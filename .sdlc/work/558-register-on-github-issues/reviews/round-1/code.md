VERDICT: PASS

I read the spec, the build report, the gate record and the core of `scripts/register_github.py`. I did not read every file in the diff, and I ran no tests.

## Notes
- The gate record for round 1 is PASS, with `./check.sh --round --remote` and exit 0 on both attempts. I did not run the gate.
- Each requirement has a named test. The builder's report says each test failed when its code was broken, except R2 and R20, which rely on `checks.md` and the module and config tests. I did not re-run those red runs.
- `_entry_of()` follows R4. It checks the marker on the first line and the author association. It enforces the size cap, requires the first heading's id to match the marker, and refuses an open fence. A comment with a second heading reads only the first entry and reports a problem naming the issue.
- D1 (raising `TRAIN_GIT_BOUND` to 532) is open as a default. The reasoning is sound and I raise no objection.
- Done well: the send record (R8) is checked in `_Run.once`, and a rerun of a retirement works from the retired mark on a comment that is already marked.
- NIT: scripts/register_github.py:732: a rerun's retire path trusts a `retired` marker found in `view()` without checking its comment's author. `view()` takes `retired` marks from any commenter, unlike `entries` and `notes`, which check `TRUSTED`. A non-member's fake marker can only matter when an entry id is being retired and that entry isn't read. In that case the fake marker can steer the label removal and issue close at the stranger's issue. This also needs a seed-labelled issue to be open. Only count marks from `TRUSTED` authors. {robustness S med}
- NIT: the build report says the `_Unreadable` refusal in R1 is held in two places, the register backend and `_tracker()`. Pick one place to hold it, or add a test that fails if either is removed. {tests S low}

Commands run: `git status`, `git diff --stat` and file reads only.
