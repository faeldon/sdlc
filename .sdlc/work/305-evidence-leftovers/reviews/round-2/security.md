VERDICT: PASS

## Notes

Both changes kept from round 1 are made. The one nit from round 1 is still true.

**Kept change 1, done: a `cd` into the main checkout no longer counts as staying in the worktree.**
- `evidence_problems()` now gives `_stayed()` only the session's own checkout: `own = _own_checkout(root)`, which is `factory._placeholders(root.as_posix(), root)`.
- The bare `<path-to-clone>` is accepted only on the citation side, through `cited_home = {own, BARE_CLONE}` in `_home_cd()`.
- `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied` uses a real worktree (`_in_tree`). Both shapes from round 1 are now refused with `CITED_NEVER_RAN`:
  - `cd <main> && pytest …`
  - `cd <main>` followed by `pytest …`
- A `cd` back into the worktree still counts as staying, and a `cd` into another change's worktree is refused.
- `_stayed()` errs towards refusing. A bare `cd`, `cd -`, `cd $VAR`, a `cd` in a brace group or loop, and an unparsable argument all count as moving away.

**Kept change 2, done: a main checkout path reached through a symlink is marked.**
- The new `_through_links()` (`plugins/factory/scripts/factory.py:4371`) resolves each absolute path in the text and writes any path under the resolved main checkout as `<path-to-clone>/…`. It runs right after the main checkout's own marking and before `root`'s.
- `scripts/factory_records.py` has the same code. `PATH_TOKEN_RE` is pinned to `factory.py`'s copy in `test_the_copies_are_the_factorys`.
- `test_a_main_checkout_through_a_symlink_is_marked` runs from a linked cwd. It asserts that `factory.repo_root()` returns the resolved worktree, then checks that both the resolved root and the linked root mark the paths, in both copies. A path beside the checkout (`…-other`) is left alone.

**Trust boundaries in the rework:**
- **Untrusted input to `_through_links()`.** It resolves every absolute-path token in a session's command and output text, which is model-controlled.
  - Symlink loops raise `OSError` or `RuntimeError`, and both are caught.
  - The work grows with the output's size, and the change brings in no shell, no eval and no write.
  - Low: resolving a path under an automount (`/net/<host>/…`) could stall on a network lookup. Only text the session already printed can trigger this, and the resolution is non-strict. I see no fix worth its cost.
- **Privacy.** The change marks more of the machine's layout than before. A path that resolves outside the checkout is left for the home and temp marks, as it was.
- **Integrity of the evidence check.** I found no way to get a citation past it:
  - The rest after `cd <own> &&` must still match a call or part the session ran, through `_expected_run()`.
  - A recorded `sh -c 'cd /x && pytest'` is never split into parts, so its `pytest` can't match a citation.

**Gate.** `build/round-2.gate.md` is `GATE: PASS` (`./check.sh`, exit 0).

**What I ran:**
- The new tests in `tests/test_evidence_record.py`, with `-k cd_`: 3 passed.
- `tests/test_hand_gate.py -k "symlink or copies_are"`: 16 passed.

**Nit, raised again word for word because no comment was added:**
- NIT: plugins/factory/scripts/evidence.py:325: `CD_MOVES_RE` sees only `cd`, `pushd` and `popd`. A call that runs elsewhere through `git -C`, `uv run --directory` or `env -C` still counts as having stayed home. This is harmless today, since the remainder still has to match a part the session ran, but a one-line comment would stop a later change from leaning on `_stayed()` too much. {docs S low}
