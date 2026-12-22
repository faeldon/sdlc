VERDICT: PASS

- FINDING: if a teammate pushes a fixup on top of a proposed change's `Close` commit (the folding 533 added), `sdlc.py checkout` on another machine refuses with "holds no … intent.md, so it isn't that change's branch". Refusing is safe and fits this spec, but the message is wrong about a branch that is that change's. `_checkout_commit()` in `scripts/sdlc.py` only recognises a `Close` at the tip; I read this in the code and didn't reproduce it. The landing's resolver noticed it too, and it is worth filing.

## Notes

**End to end, in a scratch repo with a bare remote (change pushed by hand, no tracker):**
- On the second clone, `status` listed `■ On the remote: 1` with `001-reopen-drafts → sdlc.py checkout 001`.
- `checkout 1` made `.claude/worktrees/001-reopen-drafts` on branch `001-reopen-drafts` at the remote's tip, `6e64a4a`, and ran `worktree_setup` once with both paths filled.
- The main checkout and the new worktree were both clean. The branch had no upstream, the remote's refs hadn't moved, and `last-id` read `001`.
- A second `checkout` exited 1 and named the existing worktree.
- `status` then showed the change under Planned and no longer under On the remote.

**Tests:** all 73 tests in `tests/test_checkout.py` passed, including the proposed-change and pull request paths, which I didn't try by hand because they need GitHub. The suite's result for this landing is the gate record `build/land-1.gate.md`: PASS on `./check.sh`, build `94ae7d65`.

**Checks in `checks.md` (read, not run):**
- *The docs name checkout*: I expect it to pass. All four files it looks at contain `sdlc.py checkout`.
- *No existing test was edited*: I expect it to pass. The only existing test files in the diff are `tests/test_modules.py` (4 lines added, none removed) and `tests/test_proposal_lifecycle.py` (3 added, none removed). `tests/test_checkout.py` is new, which the filter leaves out.

## Evidence

```
$ mktemp -d
$ S=<tmp>/tmp.hhQMjirrlq; P="$PWD/scripts/sdlc.py"; git init -q --bare -b main $S/remote.git && git init -q -b main $S/first && mkdir -p $S/first/.sdlc/work && printf '.claude/worktrees/\n' > $S/first/.gitignore && printf '[commands]\nworktree_setup = "echo set up {worktree} from {main}"\n' > $S/first/.sdlc/config.toml && printf '# Register\n' > $S/first/.sdlc/work/inbox.md && git -C $S/first add -A && git -C $S/first commit -qm init && git -C $S/first remote add origin $S/remote.git && git -C $S/first push -q origin main && cd $S/first && uv run --quiet --script "$P" new reopen-drafts --tier 1 --title "Reopen drafts" --worktree && git -C $S/first/.claude/worktrees/001-reopen-drafts add -A && git -C $S/first/.claude/worktrees/001-reopen-drafts commit -qm intent && git -C $S/first push -q origin 001-reopen-drafts && git clone -q $S/remote.git $S/second && git -C $S/first ls-remote origin
$ cd <tmp>/tmp.hhQMjirrlq/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py status
$ cd <tmp>/tmp.hhQMjirrlq/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 1
$ cd <tmp>/tmp.hhQMjirrlq && git -C second status --porcelain; git -C second branch -vv; git -C second config branch.001-reopen-drafts.merge; git -C second ls-remote origin; cat second/.claude/worktrees/001-reopen-drafts/.sdlc/last-id; git -C second/.claude/worktrees/001-reopen-drafts status --porcelain
$ cd <tmp>/tmp.hhQMjirrlq/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 001-reopen-drafts
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && uv run --group dev pytest tests/test_checkout.py -q -n 1
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && grep -n -A40 '^def _checkout_commit' scripts/sdlc.py; git diff --numstat f42d4078748a9dec5d6231003663b62525b9455b...HEAD -- tests; grep -c 'sdlc.py checkout' skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md
```
