VERDICT: PASS

I found no failure in the change. The only test I ran was `test_a_landing_leaves_out_what_the_base_ignores`, and it passed. The spec's end-to-end path is a landing and a train `stack`. That test runs both in a scratch repo, so I treated it as the closest path.

The test covers these cases:
- The base adds `gen/` to `.gitignore` after the change branched. An untracked `gen/out/big.bin` in the worktree no longer refuses `land`. It isn't committed, and it stays on disk.
- An untracked file the base doesn't ignore (`tool.lock`) still refuses the landing, and the refusal names only that file.
- The train's `stack` goes on past the ignored file. It still refuses an untracked `keep.bin` and a tracked edit to `gen/kept.txt`, with the original wording and no amend.
- Nothing is deleted.

The code reads the base's ignore rules from its committed tree (`ls-tree` and `show` of `refs/heads/<base>`), never from the worktree. That matches the intent's constraint that a change can't widen its own exemption. Tracked files are never exempted, because only `??` entries are filtered.

- FINDING: D1 and D2 in `decisions.md` are already answered as "seen". D1 says the "changed since its last review" signal still counts ignored files, so an `auto` landing still goes to the person. D2 says the change touches `factory.py`, which the intent's Affected list doesn't name. I didn't raise either again.

## Notes
- `.sdlc/work/405-landing-honours-the-base-ignore/checks.md` doesn't exist, so there are no acceptance checks to read.
- I didn't run the gate or the whole suite. The gate record for this round (`build/round-1.gate.md`) is `GATE: PASS` from `./check.sh`.

## Evidence
$ uv run --group dev pytest tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores -q -p no:cacheprovider -n 0
