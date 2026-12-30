VERDICT: PASS

## Notes
- The round's change does what its report says. `_direct_key(commands, commit)` now hashes the branch commit. `_check_pr` reads `refs/heads/<branch>` once to print `direct.approves`. `_land_direct` reads it again, compares the key, and builds the `Close` from that commit. It also re-reads the ref under `_main_lock` and refuses if it moved.
- **checks.md, "The close skill offers the direct answer":** I expect it to pass. It only greps `skills/close/*`, and this round didn't touch those files.
- **checks.md, "The docs name the direct landing":** I expect it to pass. The round re-wrapped one paragraph in REFERENCE.md. The greps for `Landing directly:`, `is no boundary`, `a ruleset stays optional` and `Sdlc-LandedVia: way=direct` use `[[:space:]]+`, so the new line breaks don't matter. The other greps are on files this round didn't change.
- **Not run:** I didn't run a live direct landing against a remote.

## Evidence
The gate record `build/patch-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, exit 0). I didn't run the gate again.

I read the diff of `scripts/closing.py` and `docs/REFERENCE.md`. I ran only the two tests this round added: `uv run --group dev pytest -q -n 1 tests/test_direct_landing.py -k commit_added`. Both passed:
- `test_a_commit_added_after_the_check_is_refused`
- `test_a_commit_added_while_the_run_reads_is_refused_under_the_lock`

A grep of `closing.py` shows `_direct_key` is called in only two places, `_check_pr` and `_land_direct`, and both pass the commit. Nothing else computes the old key.

`git diff fd92a7e…` also lists deletions of the change folder and `tests/test_direct_landing.py`. That comes from the base commit I diffed against, not from this round. The test file is present in the worktree and the tests ran.
