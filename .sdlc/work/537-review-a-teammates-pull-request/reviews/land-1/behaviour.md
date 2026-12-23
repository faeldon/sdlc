VERDICT: PASS

## Notes

**End to end.** I ran `scripts/sdlc.py review-pr` as a script against a scratch repo with a bare remote and the suite's fake `gh`. The pull request was a draft with auto-merge on. Its title, body, a `CLAUDE.md` and a doc line all told the reader to approve it.

- **Reading:** it chose `fresh`, `security` and `docs`, and `CLAUDE.md` appeared as `CLAUDE.md.txt`. None of the pull request's words were in the JSON.
- **Rendering:** it proposed `request changes`. The question named the login, the skipped docs review and the auto-merge warning.
- **Posting:** one review went out, with its line comment. A second post gave the same URL with `already: true` and sent nothing more.
- **Checkout:** only `main` and `origin/main` remained as refs, `git status --porcelain` printed nothing, and the workspace was gone.

**Tests and gate.** `tests/test_pull_review.py` and `tests/test_pull_request.py` gave 443 passed, 1 skipped. The gate record `build/land-1.gate.md` is a PASS of `./check.sh` on the rebased build. The one resolved conflict was in `AGENTS.md`.

**`checks.md` (read, not run):**
- **Agents:** I expect it to pass. The resolution only edited `AGENTS.md`, and round 2 found all three phrases in each of the three agent files.
- **Docs:** I expect it to pass. The resolved `AGENTS.md` keeps the new "only `/sdlc:review-pr` posts a review" sentence in place of "never merges or approves", and it keeps `/sdlc:review-pr` and `pull_review.py`.

**Commands that didn't run or failed.** My first listing command exited 75 because the machine's slots stayed short, and it ran on the retry. The first scratch setup failed on a bug in my own script, which I fixed.

Nothing was tried against real GitHub; the spec leaves that to the person. The end-to-end run depends on a setup script that I have since removed with the scratch directory. The test run is the part you can repeat.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request && uv run --group dev pytest tests/test_pull_review.py tests/test_pull_request.py -q -n 1 --dist worksteal
$ cd /tmp/rv537l.qFimMD/repo && FAKE_GH_STATE=/tmp/rv537l.qFimMD/gh.json FAKE_GH_REMOTE=/tmp/rv537l.qFimMD/github.com/o/r.git PATH=/tmp/rv537l.qFimMD/bin:$PATH uv run --quiet --script <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request/scripts/sdlc.py review-pr 12
$ cat > /tmp/rv537l.qFimMD/repo/.git/sdlc-review/12/draft.md <<'EOF'
Fresh review: ran
Security review: ran
Docs review: skipped, the run failed

## Summary
The login check is turned off.

## [important] The check is off
Where: `src/auth/login.py`:1
Turn it back on.

## Left out
- unsure one
EOF
cd /tmp/rv537l.qFimMD/repo && FAKE_GH_STATE=/tmp/rv537l.qFimMD/gh.json FAKE_GH_REMOTE=/tmp/rv537l.qFimMD/github.com/o/r.git PATH=/tmp/rv537l.qFimMD/bin:$PATH uv run --quiet --script <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request/scripts/sdlc.py review-pr --render 12
$ cd /tmp/rv537l.qFimMD/repo && FAKE_GH_STATE=/tmp/rv537l.qFimMD/gh.json FAKE_GH_REMOTE=/tmp/rv537l.qFimMD/github.com/o/r.git PATH=/tmp/rv537l.qFimMD/bin:$PATH uv run --quiet --script <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request/scripts/sdlc.py review-pr --post 12 --key 975b0450c35c
$ cd /tmp/rv537l.qFimMD/repo && FAKE_GH_STATE=/tmp/rv537l.qFimMD/gh.json FAKE_GH_REMOTE=/tmp/rv537l.qFimMD/github.com/o/r.git PATH=/tmp/rv537l.qFimMD/bin:$PATH uv run --quiet --script <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request/scripts/sdlc.py review-pr --post 12 --key 975b0450c35c && git status --porcelain && git for-each-ref && test ! -e .git/sdlc-review/12 && python3 -I -c "import json;d=json.load(open('../gh.json'));print(len(d['prs'][0]['reviews']), d['prs'][0]['reviews'])"
```
