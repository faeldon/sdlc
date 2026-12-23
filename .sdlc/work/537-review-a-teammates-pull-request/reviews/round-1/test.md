VERDICT: CHANGES

- CHANGE: scripts/pull_review.py:357: `draft.md` is a new reader of text an agent wrote, but several refusals don't say how to mend the draft. These are the stray line "under no heading" (367), "`## X` twice" (383), a finding that "says nothing" (388), and "neither a finding nor a section it takes" (390). Make each say the fix (for 390, name the accepted headings). Have `test_a_draft_that_says_too_little_is_refused` assert the mend, not only the offending name. Add the two refusals with no test (an unclosed code block, a section given twice) and several shapes a session may write, such as a backticked `Where:`, `Where: path:4-6`, `[Important]` and `**Fresh review:** ran`.
- CHANGE: tests/test_pull_review.py: nothing tests the remote URL forms people actually have, because every test remote is a disk path containing `github.com/`. A `_remote_of()` (scripts/trackers/github.py) that stopped matching `git@github.com:o/r.git` would refuse every SSH user with the suite green. Add a parametrized test that matches the SSH, `ssh://` and HTTPS forms, with and without `.git`, and refuses `o/r2` and `notgithub.com`.
- CHANGE: tests/test_pull_review.py: the spec's edge case "A draft pull request: reviewed like any other, and said to be a draft" has no test, since every fixture has `isDraft: False`. Read one with `isDraft=True` and assert `is_draft` is true and the reading succeeds.

## Notes

- NIT: tests/test_pull_review.py:176: `writes()` counts any `gh api` call without `--input` as a read, and the fake answers unknown `api` calls with success. A stray comment or label sent with `-f` or `-X` would pass R17's "only write" assertions; count `-f`, `-F`, `--field`, `--method` and `-X` as writes {tests S med}
- NIT: tests/test_pull_review.py:255: the `land-local` case commits the config, so reading `[git] land` from the working tree would pass it too. Add a case where only an uncommitted edit says `pr` {tests S med}
- NIT: tests/test_pull_request.py:379: R2's set of write flags misses `--field`, `--raw-field` and `--method=…`, so `reviewed()` could write with one unnoticed {tests S low}

**Well covered:**
- R5 compares refs, index, worktrees and `FETCH_HEAD` against a remote that has moved.
- R6 uses a real symlink that points outside the repo, and nested instruction files.
- R11 covers where each finding lands.
- R15 and R16 assert the exact payload.
- R18 covers both a send that arrived and one that didn't.
- R19 covers all four ways a pull request can have moved.

By reading the tests, I found a test for each of R1–R24 that would fail without the change. R25 and R26 are covered by `checks.md`.

**`checks.md`** (I ran neither check):
- *Agents*: I expect it to pass and to fail without the new sections. I read all three agent files, and each has the three phrases. It changes nothing in the tree.
- *Docs*: it can fail, since it needs new names and headings and rejects the old sentence, and it changes nothing. I expect it to pass, but I didn't confirm its strings in each doc because the shell was unavailable for that diff.

**The run:** `build/round-1.gate.md` records `GATE: PASS` for `./check.sh --round` (`Scope: round`, exit 0, `Tree: unchanged`). The lines it keeps show both plugin validations passing but no pytest count. `build/round-1.md` reports the builder's full `check 537` as "8277 tests passed, 109 skipped"; that is the builder's figure, not the gate's.

I ran no tests. Several of my shell commands exited 75 because the machine's slots stayed short, so I read the remaining files with the file reader. None of the three changes depends on a command that didn't run.
