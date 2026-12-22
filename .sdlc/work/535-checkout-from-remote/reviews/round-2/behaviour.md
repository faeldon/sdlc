VERDICT: PASS

## Notes

**End to end, in a scratch repo with a bare remote (change pushed by hand, no tracker):**
- On the second clone, `status` listed `■ On the remote: 1` with `001-reopen-drafts → sdlc.py checkout 001`.
- `checkout 1` made `.claude/worktrees/001-reopen-drafts` on branch `001-reopen-drafts` at the remote's tip, and ran `worktree_setup` once with both paths filled.
- The main checkout's `git status --porcelain` printed nothing, the new branch had no upstream, and the remote still had the same two branches at the same commits.

**The reworked symlink fix, by hand:** the pushed branch committed `.sdlc/last-id.tmp` as a symlink to a file outside the clones, and had no `.sdlc/last-id`. After the checkout the outside file still read `precious`, `last-id` read `001`, and the temp path was gone.

**Not tried by hand:** a proposed change with a pull request, which needs GitHub, and a setup timeout, whose limit is 15 minutes. `tests/test_checkout.py` covers both, and all 73 of its tests passed. The suite's result for this round is `build/round-2.gate.md`: PASS, `Scope: round`.

**Checks in `checks.md` (read, not run):**
- *The docs name checkout*: I expect it to pass. It passed my reading last round, and this rework only added to `docs/REFERENCE.md` among the four files it looks at.
- *No existing test was edited*: I expect it to pass. The existing test files changed are still only `tests/test_modules.py` and `tests/test_proposal_lifecycle.py`, which the rework didn't touch and which last round's reading found changed by added lines only. `tests/test_checkout.py` is new, which the filter leaves out.

`decisions.md` still has D2 open. It is a default the builder went ahead with, and nothing here depends on changing it.

## Evidence

```
$ S=<tmp>/tmp.ASj7qTaNuS; P="$PWD/scripts/sdlc.py"; git init -q --bare -b main $S/remote.git && git init -q -b main $S/first && mkdir -p $S/first/.sdlc/work && printf '.claude/worktrees/\n' > $S/first/.gitignore && printf '[commands]\nworktree_setup = "echo set up {worktree} from {main}"\n' > $S/first/.sdlc/config.toml && printf '# Register\n' > $S/first/.sdlc/work/inbox.md && git -C $S/first add -A && git -C $S/first commit -qm init && git -C $S/first remote add origin $S/remote.git && git -C $S/first push -q origin main && cd $S/first && uv run --quiet --script "$P" new reopen-drafts --tier 1 --title "Reopen drafts" --worktree && echo precious > $S/outside && ln -s $S/outside $S/first/.claude/worktrees/001-reopen-drafts/.sdlc/last-id.tmp && rm -f $S/first/.claude/worktrees/001-reopen-drafts/.sdlc/last-id && git -C $S/first/.claude/worktrees/001-reopen-drafts add -A && git -C $S/first/.claude/worktrees/001-reopen-drafts commit -qm intent && git -C $S/first push -q origin 001-reopen-drafts && git clone -q $S/remote.git $S/second && git -C $S/first ls-remote origin
$ cd <tmp>/tmp.ASj7qTaNuS/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py status
$ cd <tmp>/tmp.ASj7qTaNuS/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 1
$ cd <tmp>/tmp.ASj7qTaNuS && cat outside; echo; cat second/.claude/worktrees/001-reopen-drafts/.sdlc/last-id; echo; ls -la second/.claude/worktrees/001-reopen-drafts/.sdlc; git -C second status --porcelain; git -C second branch -vv; git -C second ls-remote origin
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && uv run --group dev pytest tests/test_checkout.py -q -n 1
```
