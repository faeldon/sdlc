The evidence check refused round 2's report because I cited a ruff command I had only run chained after an editing script, never on its own. I've now run it exactly as cited, and it passes: no lint errors, 393 files formatted. No code changed this time, and the round-2 test run came after the last code edit, so it still stands.

Round 2 fixed both kept changes and both nits. The 10 test files that cover them pass, 1125 tests. I didn't run the full suite; the script's gate runs after this report.

**KEPT, code: a `cd` to the main checkout no longer counts as "stayed home" in a worktree**
- `_stayed()` now checks a recorded `cd` against the session's own marked path only. That is `<path-to-clone>/.claude/worktrees/<name>` in a worktree, and `<path-to-clone>` in the main checkout.
- Only the citation side (`_home_cd()`) also accepts the bare `<path-to-clone>`. In a main-checkout session the two are the same, so nothing changes there.
- New case in `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied`, in a real worktree. Both shapes the reviewer gave are now refused as "the session never ran it": a recorded `cd <main> && pytest …`, and a `cd <main>` call followed by `pytest …`.

**KEPT, behaviour: a path through a symlink is now marked in a real run**
- Round 1's fix only worked when the root itself was given through the link. A real run gets its root from git, already resolved, so it never knows the link.
- `_linked_main()` is gone. In its place, `_through_links()` resolves each absolute path in the text (`PATH_TOKEN_RE`) and writes any that lands under the main checkout as `<path-to-clone>/<its place>`.
- It runs right after the main checkout is marked and before `root`. Otherwise a worktree path given through the link was marked as `<path-to-clone>/z`.
- The path marking moved into its own helper, `_marked()`. The same change is in `factory_records.py`, and the hand-gate test pins `PATH_TOKEN_RE`'s copy.
- `test_a_main_checkout_through_a_symlink_is_marked` now runs from the linked worktree with the root `repo_root()` gives, and also with a linked root. With the resolved root it failed before the fix with `<tmp>/…/link/repo/x`, as the reviewer saw.

**Nit, code: `cd` after `{`, `then`, `do` or `else`**
- `CD_MOVES_RE` now matches a `cd` after those words too.
- `test_a_cd_elsewhere_still_has_to_have_run` gained `{ cd /opt/x; }`, a `for … do cd $d; done` loop and an `if … then cd … else cd …; fi`.

**Nit, test: a session that `cd`s home before the cited home `cd`**
- Added cases where the session runs `cd <own> && ls` and `cd <own>; true` (and `<own>/` in the worktree) and the citation gets no problem. A `_stayed()` that counted every `cd` as a move would fail these.

I wrote the fixes for the two `cd` items before their tests. To make sure the tests can fail, I put the old `_stayed()` set and the old `CD_MOVES_RE` back on a temporary copy for one run. Two of the three tests failed, on exactly these new cases, and passed again once the fix was restored.

`plan.md` now describes the new symlink fix, the narrower `_stayed()` set and the added `cd` openers. Nothing was left in `notes.md`. No new decisions this round; the `[default]` on keeping `EXIT_RE` still stands.

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_evidence_record.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_land.py tests/test_modules.py tests/test_sdlc.py tests/test_windows.py tests/test_prompts.py tests/test_factory_agent.py tests/test_nothing_local.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
