VERDICT: PASS

## Notes

**End to end.** The spec names no command to run by hand against a fake GitHub. I reran the scratch script from my round 1 review in a new directory. It builds a `land = "pr"` repo with the suite's fake `gh`, then runs `new`, `ship`, `close`, `status` and a real `board` server.
- **Proposed change:** `status` gave the expected words and link for in review, changes requested, behind with auto-merge off, and merged.
- **Caching:** a second `status` made no extra pull request read or listing, and close's record was unchanged.
- **Failed reads:** the line kept close's words plus `(GitHub couldn't be read: boom)`, and `On the remote` gave the reason.
- **Teammates:** `012-sort-drafts` showed with its state, checkout command and link. The fork's pull request and the branch that isn't a change's were left out. Once that branch was pushed and fetched, it was still listed only once.
- **Board:** the first poll answered at once with `(not read yet)`, and a later poll showed the reading and `remote_changes`. The card stayed in Landing, one change was counted, and the repo's files were unchanged.

**Kept change.** `docs/REFERENCE.md` now says `status` and a running board each ask at most once every five minutes, so at most twice with both in use.

**`checks.md`, *The docs say GitHub is read*:** I didn't run it. From the doc and skill diffs I expect it to pass: every required phrase is there, and the three it forbids are gone from the changed passages.

**Not run.**
- The page's JavaScript in a browser.
- Real GitHub's answers, including `behind`, which the spec leaves to the person.
- Any tests. `build/round-2.gate.md` records a pass with round scope.

Some of my read commands exited 75 because the machine's slots stayed short; the retries ran.

## Evidence

```
$ mkdir /tmp/b536.QCu1pL/run4 && uv run --quiet --group dev python /tmp/b536.QCu1pL/e2e.py "$PWD" /tmp/b536.QCu1pL/run4
$ R=/tmp/b536.QCu1pL/run4; cd $R/repo && git switch -q -c 012-sort-drafts && mkdir -p .sdlc/work/012-sort-drafts && printf -- '---\nid: 012\nslug: sort-drafts\ntier: 1\nstage: build\n---\n\n# 012\n' > .sdlc/work/012-sort-drafts/intent.md && git add .sdlc/work/012-sort-drafts && git -c user.name=t -c user.email=t@example.com commit -qm wip && git push -q origin 012-sort-drafts && git switch -q main && git branch -qD 012-sort-drafts && git fetch -q origin && env PATH="$R/bin:$PATH" FAKE_GH_STATE="$R/gh.json" FAKE_GH_REMOTE="$R/github.com/o/r.git" uv run --quiet --script <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/scripts/sdlc.py status
```
