VERDICT: PASS

## Notes

This landing round brings in no new security problem. The kept change from the patch round (R1, `issue_drop()` reads a comment only from a trusted author) is still in place after the rebase. The conflict resolution touched only `tests/conftest.py` and `tests/test_archive.py`. The `once()` signature clash described in `land-3.md` is between 585 and 587, both already on main. This change's diff never touches `once()`, so it isn't this change's to fix.

**Where untrusted data comes in**

1. **Issue comments read into the retrospective** (`register_github.history_of()`, through `trackers/github.py` `register_history()`):
   - **Spoofing:** comments whose `association` isn't `OWNER`, `MEMBER` or `COLLABORATOR` are skipped before any mark is read. A missing association counts as `NONE`, so it is skipped too.
   - **Tampering:** a retirement's reason counts only if it is a word `RETIRE_REASONS[kind]` allows.
   - **Information disclosure:** `history_of()` keeps no login.
   - `retired_ever()` sends `holders(every=True)` comments through the same `history_of()`. `_holder()` gives each one its `association`, so the same trust rule applies.
2. **Closed `stage: dropped` issues** (`dropped_issues()` into `issue_drop()`):
   - A drop counts only if the issue was closed as not planned and its body's first line matches `DIR_RE`.
   - `reached` is checked again against `REACHED`, and each `proposed` id against `^I\d+$`.
   - An overflowed `intent.md` comment is read only from a trusted author.
   - The tracker passes each comment on as `{association, body}` alone.
3. **Into git, gh and commit messages:**
   - Every `gh` call is a list of arguments, with no shell.
   - `since` is built from a git time by `_github_since()`, and `quote(..., safe=':-')` escapes it again.
   - The `Sdlc-Seeds:` trailer (`retro._seeds_line()` into `closing._record_commit()`) holds only ids from the register's file plan, so a newline can't add a trailer.
   - Nothing from an issue becomes a path, a git ref or a shell argument. Every `_git` call in the new retro code takes shas from `git log`, or the register's path.
   - `drop_line()` checks what it writes, so it can't put a `-->` into an issue body.
4. **Offline paths:** a file register still makes no `gh` call. `next_up()` passes no `retired` to `_milestone_verdicts()`, so it stays offline.

**Info (carried from earlier rounds, nothing to change)**
- An issue form that applies both `sdlc` and `stage: dropped` could make a stranger's issue count as a drop. The issue's title then reaches the retro JSON that the insight agents read. The worst outcome is a wrong count or misleading text in a report a person reviews.
- `register_history(None)` reads every comment in the repo the first time a retrospective runs on issues. That is the person's own command and only costs GitHub API quota, so it can't be exploited.
- `_gh()` still has no timeout. That was already the case before this change.

**Done well:** the trust filter lives in core, and the tracker only reports each comment's association. When GitHub can't be read, the figures come out as null with the reason, never as 0. `json_arrays()` refuses a page that isn't a list.

**What I checked and ran**
- I read the intent, `land-3.md`, `runs/land-resolution`, the gate record `build/land-4.gate.md` (PASS; its one attempt is marked `Scope: bisect`), `decisions.md`, and my security reviews from round 1 and patch 1.
- I read the diff from `1a4445b5…` to `HEAD` for `scripts/register_github.py`, `scripts/trackers/github.py`, `scripts/closing.py`, `scripts/sdlc.py`, the sensitive parts of `scripts/retro.py`, `AGENTS.md` and `tests/round_gate.py`.
- I searched the code diff for secrets and home-directory paths and found none.
- I ran the named trust tests in the foreground: the member-only drop reason, the member and stranger tests in `test_register_github.py`, `test_history_counts_members_alone`, `test_a_file_register_s_retro_calls_no_gh` and `test_an_issue_drop_reaches_every_reader`. All 8 pass.
