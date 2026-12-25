VERDICT: PASS

The change kept from round 1 is done. A folded `Sdlc-Counted` trailer can no longer break the retrospective window, and the rework adds no new exploitable path.

## Notes

**The kept change.** `retrospectives()` (scripts/sdlc.py:11281–11287) used to split `git log` output on newlines, which is how a folded trailer raised `ValueError`.
- Each record now starts with `%x1e` (RS), and the output is split on that.
- A row that doesn't come out as exactly five NUL-separated fields is dropped.
- A folded `Sdlc-Counted` value stays inside its own record. `counted.split()` finds two tokens, so it names no start, and the window begins at the retrospective's own commit.

The new test `test_a_counted_line_that_runs_on_breaks_no_window` checks both cases: the folded trailer on another commit, and on the retrospective itself. Both pass, and `retro_due()` still answers.

**Could someone forge a row instead?** I checked whether the RS delimiter lets a contributor's commit forge a retrospective row.
- In a scratch repo, an RS byte in a subject or trailer does reach the log output.
- But a five-field row also needs NUL bytes in the message, and git refuses to write those. Both `git commit` and a hand-built `git hash-object -w` fail with `nulInCommit: NUL byte in the commit object body`.
- So an RS byte only cuts that commit's own record into pieces. The short pieces are dropped, and any five-field piece is still that commit's own sha, subject and trailer start.
- The `counted` value is only used if it is a sha already on the base branch's first-parent line (`place.get(...)`). A trailer can't point the window at an arbitrary commit, and it can't put an option-looking string into `_release_tags()`'s `merge-base --is-ancestor` call.

**The nit handed to the builder was made.** `_tree_with()` (scripts/closing.py:4717) now keeps each path's mode from the temporary index (`ls-files --stage`), and only a new path falls back to `100644`. The test `test_a_file_written_into_a_record_s_tree_keeps_its_mode` checks this (`100755`, `120000`, `100644`) and passes.

**Docs.** The AGENTS.md *Retrospectives* paragraph (lines 236–238) now says `retro-commit` proposes through `closing._record_pr()` where `land` is `"pr"`, and that the next window starts at its `Sdlc-Counted` commit. I didn't review the REFERENCE.md edits; they are the docs reviewer's.

**What I ran:**
- `git status` and `git diff --stat`: 24 files modified, 5 untracked.
- The two tests above: 3 passed (one is parametrized twice).
- A scratch-repo check of how control bytes in a commit message reach `git log` output, and whether git accepts a NUL. It left a temp folder from `mktemp -d` under the system temp directory.

I read the code I checked in place: `retrospectives()`, `window_start()`, `_tree_with()`, `_replayed_register()`, `_record_commit()`, and the record's propose, refresh, push and finish paths. The round-2 gate (`./check.sh --round`, `Scope: round`) is green.

- NIT: scripts/closing.py:4733 `ls-files --stage -- path` reads `path` as a pathspec, so a path holding glob characters could match several entries, and `split(" ", 1)[0]` would take the first one's mode. Add `--literal-pathspecs` here, as `_clear_checkout()` does. {robustness S low}
