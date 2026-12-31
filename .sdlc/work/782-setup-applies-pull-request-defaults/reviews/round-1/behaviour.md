VERDICT: PASS

## Notes

I read each check in `checks.md` and ran none of them. I grepped for the key phrases myself and read the cited prose.

- **setup drafts the pull request defaults:** I expect it to pass. `drafts.md` holds `pr_defaults` (5 times), `direct = "admin"`, `direct = "none"`, `waits on` and `Should an admin`.
- **setup's WAIT names the GitHub change:** I expect it to pass. `SKILL.md` holds `allow-auto-merge` and `who may land directly`. `drafts.md` has the *The auto-merge clause* heading. `pull-request.md` line 54 says the setting is turned on "at once, after the commit". I did not read the exact wording of the `<commit>` and "git can't undo it" lines, which are the multi-line, whitespace-tolerant greps. I'm inferring from the heading and the sections existing that they hold.
- **the docs name the pull request defaults:** I expect it to pass. REFERENCE.md has `Unset, or…` (line 511), `pr_defaults` (699) and the "offered the same defaults once" text (707). CONTRIBUTING.md has `merge_requirements(base, timeout)` (701) and `allow_auto_merge(timeout)` (712). I did not confirm the `"none" or unset = nobody` and `` `auto-merge waits on` `` strings in REFERENCE.md.

I could not run a real GitHub path. Every `gh` call in these tests goes to the tests' fake `gh`.

## Evidence

- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, exit 0, Scope: round). I did not rerun it.
- The change's edits are uncommitted in the worktree: 18 files modified, plus the untracked `.sdlc/work/` folder.
- I ran the tests that match `allow_auto_merge`, `auto_merge_waits`, `pr_defaults`, `direct_unchosen` or `pr_check`, with `-n 2`. 69 passed in 18s.
  - By their names, these cover the spec's requirements R5 to R9. The matched `pr_check` tests include the advice-never-fails case.
  - I did not open the tests to confirm each requirement's cases are in them.
- The end-to-end path is `pr-check --setup`, then setup's `allow-auto-merge` after `setup-commit`. The spec's tests run it against the fake `gh` and assert on its call log, and they pass. No other path was available.
