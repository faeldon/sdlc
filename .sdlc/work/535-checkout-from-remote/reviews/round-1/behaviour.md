VERDICT: PASS

## Notes

**End to end, in a scratch repo with a bare remote (change pushed by hand, no tracker):**
- On the second clone, `status` listed `■ On the remote: 1` with `001-reopen-drafts → sdlc.py checkout 001`.
- `checkout 1` made `.claude/worktrees/001-reopen-drafts` at the remote branch's tip and ran `worktree_setup` once, with both paths filled.
- The main checkout stayed clean, the new branch had no upstream, and the remote refs showed the same two branches.
- A second checkout and `checkout 9` each exited 1 with a `⚠` line naming the cause. The section then left `status`.

**Proposed change with a pull request:** I didn't try this by hand, since it needs GitHub. `tests/test_checkout.py` covers it against the fake `gh` (waiting, refreshing and finishing from the second machine), and all 70 of its tests passed. The suite's result for this round is `build/round-1.gate.md`: PASS, `Scope: round`.

**Checks in `checks.md` (read, not run):**
- *The docs name checkout*: I expect it to pass. The status skill, `docs/REFERENCE.md`, `docs/FEATURES.md` and `AGENTS.md` all name `sdlc.py checkout`. In `AGENTS.md` it wraps across a line, which the check's `tr -s` joins.
- *No existing test was edited*: I expect it to pass. The only existing test files changed are `tests/test_modules.py` and `tests/test_proposal_lifecycle.py`, both by added lines only. `tests/test_checkout.py` is new, which the filter leaves out.

**One retry:** the first run of the command that inspects the second clone exited 75 (the machine's slots stayed short). It ran when tried again.

`decisions.md` still has D2 open. It is a default the builder went ahead with, and nothing here depends on changing it.

## Evidence

```
$ S=<tmp>/tmp.358SBdPntB; P="$PWD/scripts/sdlc.py"; git init -q --bare -b main $S/remote.git && git init -q -b main $S/first && mkdir -p $S/first/.sdlc/work && printf '.claude/worktrees/\n' > $S/first/.gitignore && printf '[commands]\nworktree_setup = "echo set up {worktree} from {main}"\n' > $S/first/.sdlc/config.toml && printf '# Register\n' > $S/first/.sdlc/work/inbox.md && git -C $S/first add -A && git -C $S/first commit -qm init && git -C $S/first remote add origin $S/remote.git && git -C $S/first push -q origin main && cd $S/first && uv run --quiet --script "$P" new reopen-drafts --tier 1 --title "Reopen drafts" --worktree && git -C $S/first/.claude/worktrees/001-reopen-drafts add -A && git -C $S/first/.claude/worktrees/001-reopen-drafts commit -qm intent && git -C $S/first push -q origin 001-reopen-drafts && git clone -q $S/remote.git $S/second && git -C $S/first ls-remote origin
$ cd <tmp>/tmp.358SBdPntB/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py status
$ cd <tmp>/tmp.358SBdPntB/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 1
$ cd <tmp>/tmp.358SBdPntB/second && git status --porcelain && git branch -vv && git -C .claude/worktrees/001-reopen-drafts status --short && ls .claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts && git ls-remote origin
$ cd <tmp>/tmp.358SBdPntB/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 001-reopen-drafts; echo "exit=$?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 9; echo "exit=$?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py status
$ uv run --group dev pytest tests/test_checkout.py -q -n 1
```
