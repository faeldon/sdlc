VERDICT: PASS

After the rebase, the change still does what the spec says on every path I ran, and I found nothing to change.

## Notes

**End to end**
- **Pull request tests:** the selected tests passed (158), covering the quoting, a dropped change that had merged, `--unrecorded` and `pr-check`.
- **Handoffs:** the 4 handoff and own-repo close tests in `tests/test_adoption.py` passed.
- **Skills:** the setup and close-question tests in `tests/test_skills.py` passed (60).
- **Full suite:** I didn't run it. The landing gate record (`build/land-1.gate.md`) is green on this build.
- **`pr-check` on the real repo:** `merged branches deleted` appears, reads `unmet` and names "Automatically delete head branches". The command exited 1 only because of the `base branch` prerequisite: local `main` has a commit (`6a190acc File 2026-12-23-1`) that `origin` lacks. That isn't this change's doing.
- **Quoting probe:** references directly after a keyword come out in backticks, ordinary prose is unchanged, and a second pass changes nothing. The link-target form is settled as D2 in `decisions.md`, so I haven't raised it again.
- **Working tree:** `git status` shows changes only under the change folder's `build/` and `runs/`. I wrote none of them.

**Checks in `checks.md`**, read against the diff and not run. I expect each to exit 0:
- **Setup says a repo can land through pull requests:** Step 0's `complete` stop and Step 6 hold the phrases it greps for.
- **The reference says what is quoted:** *Landing through a pull request* holds `fixes `#12``, `merged branches deleted` and `` `/sdlc:setup` offers ``.
- **The tracker's interface:** *Writing a tracker* gains `defused(text)` and `delete_branch`.

**Not run**
- Whether GitHub really ignores a quoted reference needs the spec's throwaway-repo check by a person.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && uv run --group dev pytest -q tests/test_pull_request.py -k "defus or sent_as or closes_nothing or still_close or dropped or drop_ or unrecorded or pr_check or proposal_of_none or a_merged"
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && uv run --group dev pytest -q tests/test_adoption.py -k "pull_request or through_both or merged_code"
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && uv run --group dev pytest -q tests/test_skills.py -k "setup or question_is_the_script_s"
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && PATH=/opt/homebrew/bin:$PATH uv run --quiet --script scripts/sdlc.py pr-check
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && python3 -c "
import sys
sys.path.insert(0, 'scripts/trackers')
import github
for t in ['fixes #12', 'see #12, the fix for drafts', '**Fixes:** #12', 'Closes o/r#12 and GH-3']:
    out = github.Tracker.defused(t)
    print(repr(t), '->', repr(out), github.Tracker.defused(out) == out)
"; git status --short; wc -l skills/setup/SKILL.md
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && git diff 6a190acc6cb9c49c6b0e257b3c943a18f3f4b5d9...HEAD -- skills docs
```
