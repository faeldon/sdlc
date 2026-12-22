VERDICT: PASS

The change does what the spec says on every path I ran, and I found nothing to change.

## Notes

**End to end**
- **The change's tests:** the pull-request tests I selected passed (158), covering the quoting, a dropped change that merged, `--unrecorded` and `pr-check`. The 4 handoff and own-repo close tests in `tests/test_adoption.py` passed, and so did the setup and question tests in `tests/test_skills.py` (59 across that run).
- **The full suite:** my `-k` filter also applied to `tests/test_stage_lifecycle.py`, so that run doesn't show the list test that failed in the gate's first attempt. The gate record's second attempt is green and is what covers it.
- **`pr-check` against the real repo and GitHub:** the new `merged branches deleted` line appears, reads `unmet`, and names "Automatically delete head branches". The command exited 1 only because of the `base branch` prerequisite: local `main` has a commit that `origin` lacks. That has nothing to do with this change.
- **Quoting probe:** `fixes #12` and `**Fixes:** #12` come out with the reference in backticks, and ordinary prose is unchanged. In `fixes [#12](…/issues/12)` the link target stays as it was, which D2 in `decisions.md` already raises, so I haven't raised it again.

**Checks in `checks.md`**, read against the files and not run. I expect each to exit 0:
- **Setup says a repo can land through pull requests:** Step 0's `complete` stop and Step 6 hold all the phrases it greps for, and the headings that bound its ranges exist. `SKILL.md` is at 150 lines.
- **The reference says what is quoted:** *Landing through a pull request* holds `fixes `#12``, `merged branches deleted` and `` `/sdlc:setup` offers ``.
- **The tracker's interface:** *Writing a tracker* lists `defused(text)` and `delete_branch`.

**Not run**
- Whether GitHub really ignores a quoted reference needs the spec's throwaway-repo check by a person.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && uv run --group dev pytest -q tests/test_pull_request.py -k "defusing or sent_as_it_is or prose_closes_nothing or still_closes or dropped or drop_ or unrecorded or pr_check or proposal_of_none or a_merged"
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && uv run --group dev pytest -q tests/test_adoption.py -k "pull_request or through_both or merged_code"
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && uv run --group dev pytest -q tests/test_skills.py -k "setup or question_is_the_script_s" tests/test_stage_lifecycle.py
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && PATH=/opt/homebrew/bin:$PATH uv run --quiet --script scripts/sdlc.py pr-check
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && python3 -c "
import sys
sys.path.insert(0, 'scripts/trackers')
import github
for t in ['fixes #12', 'see #12, the fix for drafts', 'fixes [#12](https://github.com/o/r/issues/12)', '**Fixes:** #12', 'fixes \`#12\`']:
    out = github.Tracker.defused(t)
    print(repr(t), '->', repr(out), github.Tracker.defused(out) == out)
"
$ cd <path-to-clone>/.claude/worktrees/532-pr-landing-hardening && grep -nE '^## Step|^## Writing a tracker|^### Landing through a pull request|^### Whether the factory' skills/setup/SKILL.md docs/CONTRIBUTING.md docs/REFERENCE.md; wc -l skills/setup/SKILL.md; git status --short
```
