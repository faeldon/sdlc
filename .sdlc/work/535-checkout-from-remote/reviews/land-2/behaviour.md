VERDICT: PASS

- FINDING: if a teammate has already pushed a fixup on top of a proposed change's `Close` commit, `sdlc.py checkout` on another machine would refuse with "holds no … intent.md, so it isn't that change's branch". Refusing is safe, but the message is wrong, because the branch is that change's. `_checkout_commit()` in `scripts/sdlc.py` only recognises a `Close` at the tip. The tests I read cover a fixup pushed after the checkout, not before it. I found this by reading the code and didn't reproduce it. A search for "fixup" in this change's `findings.md` and the register found nothing, so it is worth filing.

## Notes

**End to end, in a scratch repo with a bare remote (change pushed by hand, no tracker):**
- On the second clone, `status` listed `■ On the remote: 1` with `001-reopen-drafts → sdlc.py checkout 001`.
- `checkout 1` made `.claude/worktrees/001-reopen-drafts` on branch `001-reopen-drafts` at the remote's tip, `9e96610`, and ran `worktree_setup` once with both paths filled.
- The main checkout and the new worktree were both clean. The branch had no upstream, the remote's refs matched what the first clone pushed, and `last-id` read `001`.
- A second `checkout` exited 1 and named the existing worktree.

**Tests:** all 78 tests in `tests/test_checkout.py` passed, including the proposed-change and pull request paths, which I didn't try by hand because they need GitHub. The suite's result for this landing is the gate record `build/land-2.gate.md`: PASS on `./check.sh`, build `3e1543e4`.

**Checks in `checks.md` (read, not run):**
- *The docs name checkout*: I expect it to pass, since all four files it looks at contain `sdlc.py checkout`.
- *No existing test was edited*: I expect it to pass. The only existing test files in the diff are `tests/test_modules.py` (4 lines added, none removed) and `tests/test_proposal_lifecycle.py` (3 added, none removed). `tests/test_checkout.py` is new, which the check's filter leaves out.

Four read-only commands first exited 75 because the machine's slots stayed short. Each ran when tried again.

## Evidence

```
$ mktemp -d
$ S=<tmp>/tmp.XvDsR4sOmw; P="$PWD/scripts/sdlc.py"; git init -q --bare -b main $S/remote.git && git init -q -b main $S/first && mkdir -p $S/first/.sdlc/work && printf '.claude/worktrees/\n' > $S/first/.gitignore && printf '[commands]\nworktree_setup = "echo set up {worktree} from {main}"\n' > $S/first/.sdlc/config.toml && printf '# Register\n' > $S/first/.sdlc/work/inbox.md && git -C $S/first add -A && git -C $S/first commit -qm init && git -C $S/first remote add origin $S/remote.git && git -C $S/first push -q origin main && cd $S/first && uv run --quiet --script "$P" new reopen-drafts --tier 1 --title "Reopen drafts" --worktree && git -C $S/first/.claude/worktrees/001-reopen-drafts add -A && git -C $S/first/.claude/worktrees/001-reopen-drafts commit -qm intent && git -C $S/first push -q origin 001-reopen-drafts && git clone -q $S/remote.git $S/second && git -C $S/first ls-remote origin
$ cd <tmp>/tmp.XvDsR4sOmw/second && uv run --quiet --script <path-to-clone>/scripts/sdlc.py status
$ cd <tmp>/tmp.XvDsR4sOmw/second && uv run --quiet --script <path-to-clone>/scripts/sdlc.py checkout 1
$ cd <tmp>/tmp.XvDsR4sOmw && git -C second status --porcelain; git -C second branch -vv; git -C second config branch.001-reopen-drafts.merge; git -C second ls-remote origin; cat second/.claude/worktrees/001-reopen-drafts/.sdlc/last-id; git -C second/.claude/worktrees/001-reopen-drafts status --porcelain
$ cd <tmp>/tmp.XvDsR4sOmw/second && uv run --quiet --script <path-to-clone>/scripts/sdlc.py checkout 001-reopen-drafts
$ uv run --group dev pytest tests/test_checkout.py -q -n 1
$ git diff --numstat e3861269574f5688103ea197ba4236caf134dbc3...HEAD -- tests
$ grep -c 'sdlc.py checkout' skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md
$ grep -n -A45 '^def _checkout_commit' scripts/sdlc.py
$ grep -c -i 'fixup' .sdlc/work/535-checkout-from-remote/findings.md .sdlc/work/inbox.md
```
