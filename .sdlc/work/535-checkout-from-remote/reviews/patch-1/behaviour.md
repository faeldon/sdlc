VERDICT: PASS

The round's two kept changes behave as described, both on this worktree and on a scratch copy of `main` (which has 533) with this change applied.

- **Teammate's push:** after `checkout`, close on the second machine still reads the pull request, with or without the link. Here, two tests pass and the two folding tests are skipped because they need 533.
- **Folding, with 533:** all four teammate tests pass in the scratch copy. Close asks the fold question, prints no `--force-with-lease`, and folds the commit on a yes.
- **New docs bullet:** it matches what happens. With 533 underneath, `checkout` of a branch a teammate pushed to refuses with "holds no .sdlc/work/001-thing/intent.md, so it isn't that change's branch".
- **Gate:** `build/patch-1.gate.md` records PASS for the round check (`./check.sh --round`, scope round). I did not run the gate or the whole suite.

## Notes

**Checks in `checks.md`** (read, not run):
- *The docs name checkout:* I expect it to pass. This round only adds a bullet to `docs/REFERENCE.md`, and `build/land-accept.md` records the check passing on the earlier build.
- *No existing test was edited:* I expect it to pass. Against the merge base, `tests/test_checkout.py` is new, and `tests/test_modules.py` (+4, -0) and `tests/test_proposal_lifecycle.py` (+3, -0) only gain lines.

**Scratch copy:** I built it in a `mktemp` directory from `git archive main`, merging this change's files with `git merge-file`. `scripts/closing.py` conflicted only in its module docstring, where I kept one side. `AGENTS.md` also conflicted and I left it unresolved, since these tests don't read it. I also ran all of `tests/test_checkout.py` there and all 77 passed; that call included a heredoc edit of the docstring, so I don't cite it. The probe file `tests/test_zz_probe.py` exists only in the scratch copy. Nothing in the repo was changed.

**The person's own check** (spec, *Verification*) on a real GitHub repo is still to be done. I did not run it.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && uv run --group dev pytest -q -rs -n "${SDLC_CPUS:-1}" tests/test_checkout.py -k "teammate"
$ cd <tmp>/tmp.HyJU7WqH6I/stack && uv run --group dev pytest -q -rs -n 2 tests/test_checkout.py -k teammate
$ cd <tmp>/tmp.HyJU7WqH6I/stack && uv run --group dev pytest -q -s tests/test_zz_probe.py::test_probe_checkout_after_push
$ git diff --name-status dc99970b6febddc28219b13f88a2009eebf42d79 -- tests && git diff --numstat dc99970b6febddc28219b13f88a2009eebf42d79 -- tests
```
