VERDICT: PASS

## Notes

**The change kept from round 2 is done.** In both copies, `_through_links()` now keeps the trailing `/` when it rewrites a path (`plugins/factory/scripts/factory.py:4371`, `scripts/factory_records.py:1410`). `PATH_TOKEN_RE` stops before `*`, so `<link>/repo/*.py` ends at `<link>/repo/` and keeps its `/`, which gives `<path-to-clone>/*.py`. That is what the direct path gives. The new test `test_a_main_checkout_through_a_symlink_is_marked` (`tests/test_hand_gate.py`) covers four shapes through the link and checks them against the direct path in both copies: `ls …/*.py`, `ls …/src/`, `cd …/` and a bare `cd …`. It also uses the resolved root a real run gets from `repo_root()`, which closes the settled round-2 point about a test with a linked root. `PATH_TOKEN_RE` is now among the copies pinned in `test_the_copies_are_the_factorys`.

**Trust boundaries checked.**
- **What `_through_links()` reads:** the text it rewrites is a session's command stream or a reply, so the model writes it. It only calls `Path.resolve()` on paths in that text, which reads the filesystem and runs nothing. A symlink loop or an unresolvable path raises `OSError`/`RuntimeError`, which is caught, and the text is left as it was.
- **Can a symlink turn a citation into one the session didn't run?** A path is written as `<path-to-clone>` only when it really resolves under the main checkout, so the record still says where the command ran. In a worktree session, `_stayed()` gets only the session's own marked path (the settled round-2 fix). A `cd` through a link into the main checkout is still recorded as leaving, so the main checkout can't vouch for a worktree this way.
- **What this rework touches:** no secrets, dependencies, shell calls or destructive steps.

**What I ran:** the gate record `build/round-3.gate.md` shows PASS for `./check.sh`. I also ran `pytest tests/test_hand_gate.py -k "symlink or copies or placeholders"`, and all 17 selected tests passed.

The round-2 nit below is still true: the comment above `CD_MOVES_RE` (`evidence.py:323`) still says nothing about `git -C`, `uv run --directory` or `env -C`.

- NIT: plugins/factory/scripts/evidence.py:325: `CD_MOVES_RE` sees only `cd`, `pushd` and `popd`. A call that runs elsewhere through `git -C`, `uv run --directory` or `env -C` still counts as having stayed home. This is harmless today, since the remainder still has to match a part the session ran, but a one-line comment would stop a later change from leaning on `_stayed()` too much. {docs S low}
