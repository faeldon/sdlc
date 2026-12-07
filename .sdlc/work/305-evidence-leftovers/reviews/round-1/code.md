VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/evidence.py:682: In a worktree session, `_stayed()` gets the same `own` set as the citation, which includes the bare `<path-to-clone>`. In a recorded call that bare mark means the main checkout, so a `cd` there is not seen as leaving. I confirmed that a citation of `cd <path-to-clone>/.claude/worktrees/305-x && pytest -q` is satisfied by a recorded `cd <path-to-clone> && pytest -q`, and also by `cd <path-to-clone>` followed by `pytest -q`. A run in the main checkout therefore vouches for the worktree, which breaks 300's one-way rule and the intent's "a `cd` into any other directory still has to have run". Fix: give `_stayed()` only the session's own marked path, `{factory._placeholders(root.as_posix(), root)}`, and keep the bare mark for the citation side (`_home_cd()`) alone. In a main-checkout session the two are the same, so nothing changes there. Add a test in a real worktree (`_in_tree`) where both call shapes above are still refused with `CITED_NEVER_RAN`.

## Notes

- NIT: [correctness] plugins/factory/scripts/evidence.py:325: `CD_MOVES_RE` misses a `cd` after `{`, `then`, `do` or `else`. With `{ cd /opt/x; }` or `for d in /opt/x; do cd $d; done` followed by `pytest -q`, `_stayed()` is still true, so a run elsewhere satisfies the home citation. Match those openers too and add one case to `test_a_cd_elsewhere_still_has_to_have_run` {robustness S med}
- NIT: [correctness] plugins/factory/scripts/factory.py:4364: `_linked_main()` only learns of a symlink from `root`'s own path. `repo_root()` takes `git rev-parse --show-toplevel`, which as far as I know returns the resolved path. If so, a production run never marks a citation written through a link, and the new test passes only because it hands in a linked `root`. Running the factory from a symlinked checkout and checking what `root` it passes would settle it {robustness M low}

**Done well**
- The `cd` rule only applies when the citation as written found no run, and only when the rest of the chain did. Otherwise the refusal reads as before.
- The build kept `EXIT_RE`, because `session_calls()` still reads it, and said why (D1).
- Removing the ship-side exit reader is clean: I found no other reader of `findings_evidence()`'s old shape.

**What I ran**
- I read the gate record. Attempt 2 passed; attempt 1's two board failures were fixed in the test fixture.
- I did not run the gate or any tests.
- I ran one read-only Python snippet calling `_expected_run()`, `_home_cd()` and `_stayed()` on sample call lists. It produced the results quoted in the change and the first nit.
