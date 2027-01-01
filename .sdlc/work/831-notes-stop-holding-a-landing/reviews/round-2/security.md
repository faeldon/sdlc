VERDICT: PASS

## Notes

I found nothing Critical, High or Medium in the round-2 rework, so there is no change or decision to raise.

**The change kept from round 1 was made.** The `[code]` change at `landing.py:3718` asked for the notes to come from the landing commit. Round 2 removes `_train_notes()` and adds `train.commit_notes()` (`train.py:4194`). The train now records each change's notes from its landing commit's message, at the point where it first records that commit (`train.py:1552`). That covers both cases the change named:
- **A commit made before the train:** one a stopped train put back runs the same branch and gets its notes recorded.
- **An amended patch round:** that path returns to `commit` before `pre` is set, so the notes are read after the amend.

`test_the_loops_end_reports_the_notes_of_a_commit_made_before_it` tests the first case. It changes `decision.md` after the commit and checks that the report follows the commit. The code reviewer decides whether that fully settles the change; I found nothing in it that weakens a control.

**Where outside data comes in now.** The only new input is the landing commit's message, read with `git log -1 --format=%B <sha>`.
- **Injection:** the sha comes from `git rev-parse` inside `_landing_commit()` (`train.py:416`) and is passed as a list of arguments, never through a shell. Nothing can be injected and nothing can be read as an option.
- **Tampering:** the message is parsed only into the `notes` field of the train's exit JSON, which is information only. It feeds no signal, no `--by auto` refusal and no hold, so a message someone wrote by hand could at worst misreport the notes.
- **Repudiation:** the report now matches what the commit says, not a `decision.md` that changed later. That is a truer audit trail than round 1's.
- **Information disclosure:** the notes were already in the commit, so the report shows nothing new.

**Info (no fix needed):**
- **Old-format commits:** `commit_notes()` only knows the new headings. A commit written before this change, with notes under `Shown at landing:`, reads as having none. This only matters for a commit that a person landed, was put back, and is then landed again by an `auto` train. The commit itself still holds the notes, so only the exit JSON's `notes` list is missing them.
- **The round-1 Info point still stands:** whether a note stops the landing rests on how the approver labels it, and a drifting approver would let the change land. The intent accepted this trade-off.

**What I checked:**
- I read the intent, my round-1 review, and the diffs of `landing.py`, `train.py` and `tests/test_train.py`.
- `grep` found no caller of `_train_notes()` left, and shows `NOTES_HEADS` is read only by `commit_notes()`.
- The gate record `build/round-2.gate.md` shows PASS for `./check.sh --round --remote` (`Scope: round`, exit 0). I ran neither the gate nor any tests.
