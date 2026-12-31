VERDICT: PASS

## Notes

I found no Critical or High issues. The change adds no new place where untrusted data enters. Close's existing guards stay in force, nothing new pushes, and nothing new reaches a shell.

**Trust boundaries and STRIDE**
- **The GitHub issue's text and labels (untrusted: anyone with triage or write access can edit them).** `archive()` only compares this text against what close renders, and compares the labels sdlc manages. A mismatch takes the existing write path: `_body()` keeps the filer's part, `_reconcile()` changes only managed labels, and `_fill_and_close()` skips comments by header and closes nothing already closed.
  - Tampering: someone who edits a landed issue can make a rerun write the landed text again. That puts the record back. It leaks nothing and grants nothing.
  - Denial of service: the worst case is one extra `issue edit` per rerun, and only while a change's folder still stands.
  - A dropped change's issue keeps its old comparison, because `labelled` is always true for `not planned`.
- **The finish step (the yes that covers it).** `_finish_landed()` skips `_close_guards()`, but the change has already landed, so those guards ran before its `Close`.
  - Close's deploy and cleanup still go through `_approved()`. It passes `--approved` only when `--check`'s deploy and cleanup match the train's `close_plans`, and otherwise stops naming both.
  - It never passes `--way direct` and writes nothing in the worktree.
  - On a local landing, the only push is close's own unforced `push` step, which the landing's yes already covered.
  - The `landed` mark it acts on comes from the train's state in the git common dir, written by the plugin. That is the same-user trust the train already relies on, not a new boundary.
- **The `Close` commit's trailers and the proposal entry.** `unknown_fixes()` reads `git show -s --format=%B <sha>` and puts bug ids into the report. Where the sha comes from:
  - `close_on_trunk()`'s `%H` output;
  - the entry's `direct` or `close`, which close writes from its own commits;
  - for an entry made on another machine, `adopt_proposal()`, which rev-parses the sha.

  No untrusted value reaches git as an option, and the ids are only shown.
- **`status` and `train_of()`.** These only read: one `git log --grep` per shipped change whose worktree still stands, plus one new `ready` key in the JSON (D1, a spec decision rather than a security one).

**Low / Info**
- `close_on_trunk()` builds a `--grep` regex from the branch name without escaping it. This was already true of `put_back()`. Branch names come from `NNN-slug`, so there is nothing to exploit; this is not a finding.
- `_labels_held()` compares against `_wanted(change) - {ARCHIVE_LABEL}` where the spec says `_wanted(change)`. That affects correctness (whether a rerun edits the issue), not security, so I'm leaving it to the correctness pass.

**Done well:** the finish is a rerun of close's own code rather than a copy of its steps. So the existing guards (`_approved()`, no second push, close refusing a worktree that isn't clean) cover it, and the tracker interface is unchanged.

**What I checked:**
- I read the intent, spec, `decisions.md`, the gate record (`GATE: PASS`, round scope) and the diff of `landing.py`, `train.py`, `closing.py`, `land_change.py`, `sdlc.py` and `trackers/github.py`.
- I traced how a proposal entry's `close` gets its value (`_held_here()`, `adopt_proposal()`).
- I ran `tests/test_archive.py`: 248 passed.
