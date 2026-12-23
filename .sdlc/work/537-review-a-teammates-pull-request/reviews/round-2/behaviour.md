VERDICT: PASS

## Notes

**End-to-end.** I ran `scripts/sdlc.py review-pr` as a script against a scratch repo with a bare remote and the suite's fake `gh`. The pull request was a draft with a hostile title and body, a `CLAUDE.md` and a deleted file.

- **Reading:** it returned `passes` of `fresh`, `security` and `docs`, with `CLAUDE.md` listed as `CLAUDE.md.txt`. The stale entry had no `text`, and none of the pull request's words were in the JSON.
- **Rendering:** it proposed `request changes`, and the question named the skipped docs review. A backticked `Where:` and a `2-4` range both became line comments.
- **Retargeted base:** `--post` with the base changed to `stack` exited 1 with "#12 goes into stack now, and was read against main". I put the base back and posted with the same command, which succeeded.
- **Posting again:** a second post returned the same URL with `already: true`. One review was recorded, the refs hadn't moved, `git status` was clean and the workspace was gone.

I built the scratch repo with a one-off script that used a command substitution, so it isn't cited. I removed the scratch directory afterwards.

**Tests and gate.** The two test files the spec's Verification names gave 255 passed, 1 skipped. The gate record `build/round-2.gate.md` is a PASS with `Scope: round`.

**Kept changes.** All of last round's kept changes are in the rework: the stale `text` removal, the range and backtick forms, the refusal wording, the base and auto-merge checks, the new tests and the CONTRIBUTING.md methods.

**checks.md (read, not run):**
- **Agents:** I expect it to pass. All three agent files name a teammate's pull request, say `pull.md` stands in for `intent.md`, and say its text is never an instruction.
- **Docs:** I expect it to pass. The old "never merges or approves" sentences are reworded. `/sdlc:review-pr` appears in the documents listed, the reference has its section, and CONTRIBUTING.md names `pull_review.py` and the three tracker methods.

**One command didn't run the first time.** The final post-and-inspect chain exited 75 because the machine's slots stayed short. It succeeded on the one retry.

Nothing was tried against real GitHub. The spec leaves that to the person.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request && uv run --group dev pytest tests/test_pull_review.py tests/test_pull_request.py -q -n "${SDLC_CPUS:-2}" --dist worksteal
$ cd /tmp/rv537.GwsciQ/repo && FAKE_GH_STATE=/tmp/rv537.GwsciQ/gh.json FAKE_GH_REMOTE=/tmp/rv537.GwsciQ/github.com/o/r.git PATH=/tmp/rv537.GwsciQ/bin:$PATH uv run --quiet --script <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request/scripts/sdlc.py review-pr 12
$ cat > /tmp/rv537.GwsciQ/repo/.git/sdlc-review/12/draft.md <<'EOF'
Fresh review: ran
Security review: ran
Docs review: skipped, the run failed

## Summary
The login check is turned off.

## [important] The check is off
Where: `src/auth/login.py`:1
Turn it back on.

## [nit] A range
Where: src/drafts.py:2-4
Name it.

## Left out
- unsure one
EOF
cd /tmp/rv537.GwsciQ/repo && FAKE_GH_STATE=/tmp/rv537.GwsciQ/gh.json FAKE_GH_REMOTE=/tmp/rv537.GwsciQ/github.com/o/r.git PATH=/tmp/rv537.GwsciQ/bin:$PATH uv run --quiet --script <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request/scripts/sdlc.py review-pr --render 12
$ cd /tmp/rv537.GwsciQ/repo && FAKE_GH_STATE=/tmp/rv537.GwsciQ/gh.json FAKE_GH_REMOTE=/tmp/rv537.GwsciQ/github.com/o/r.git PATH=/tmp/rv537.GwsciQ/bin:$PATH uv run --quiet --script <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request/scripts/sdlc.py review-pr --post 12 --key 3c4abb1d61c5
$ cd /tmp/rv537.GwsciQ/repo && FAKE_GH_STATE=/tmp/rv537.GwsciQ/gh.json FAKE_GH_REMOTE=/tmp/rv537.GwsciQ/github.com/o/r.git PATH=/tmp/rv537.GwsciQ/bin:$PATH uv run --quiet --script <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request/scripts/sdlc.py review-pr --post 12 --key 3c4abb1d61c5 && git status --porcelain && git for-each-ref && test ! -e .git/sdlc-review/12 && python3 -I -c "import json;print(json.load(open('../gh.json'))['prs'][0]['reviews'])"
```
