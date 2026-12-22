I merged all three conflicted files and kept all three changes; I had to drop nothing that any spec requires. The tests I ran now pass (one skipped), but I didn't run the full gate.

**`scripts/closing.py`** (module docstring only)
- From 533 and 534, already stacked: the three callers of the forced push, `_push_tags()`, and the folding of a teammate's fixups.
- From 535: `sdlc.py checkout` also writes the proposal record, through `proposed_entry()` and `adopt_proposal()`.
- 535's "`_push_change()` is called only by `_propose()`" was the older wording, which 534 had already replaced, so I kept 534's.

**`tests/test_modules.py`**
- `CLOSING_NAMES` holds both sets of additions: 534's three release names and 535's three checkout names.

**`AGENTS.md`**
- **Conflict:** I took 535's `checkout` sentences; the rest of the two sides was the same text, and 533's additions stayed around it.
- **Over the length cap:** with all three stacked, `## Architecture` went past the 400 lines a test allows, so I also shortened text outside the conflict. It is now exactly 400 lines.
  - In the pull request paragraph, I tightened 533's and 535's sentences. The map no longer mentions the `Co-authored-by:` credit, "keeps its one shape", `_read_fixups()` or `proposed_entry()`. "Anything in or replacing `work_rel()`" now reads "a change to `work_rel()`".
  - In the releasing paragraph, I tightened 534's sentences. It no longer says the commit goes as `sdlc-release` alone (the push rule further down still does), or that a later run waits, remakes or tags.
  - I also rejoined two wrapped lines in the tiers paragraph.
- **For reviewers:** check that shortening, since it is the one part that goes beyond joining the two sides. The next change that adds to this section will hit the cap again.

**Noticed and left alone:** 533 and 535 meet in a case neither one covers. If a teammate has pushed fixups on top of the `Close` commit, `sdlc.py checkout` on another machine sees a tip with no change folder. It refuses with "holds no … intent.md, so it isn't that change's branch" (`_checkout_commit()` in `scripts/sdlc.py`). Refusing is safe and fits 535's spec, but the message is misleading for a branch that is that change's. It is worth filing.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_feature_map.py tests/test_modules.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_host_cases.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_checkout.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_adoption.py tests/test_windows.py
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && uv run --group dev ruff check scripts/closing.py tests/test_modules.py && uv run --group dev ruff format --check scripts/closing.py tests/test_modules.py && ! git grep -nE '^(<<<<<<<|=======|>>>>>>>)( |$)' -- AGENTS.md scripts/closing.py tests/test_modules.py
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && awk '/^## Architecture/{f=1} /^## Invariants the tests/{f=0} f' AGENTS.md | wc -l
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && git grep -n -e 'Co-authored-by' -e 'proposed_entry' -e 'def _release_pr' -e 'def _read_fixups' -- docs/REFERENCE.md scripts/closing.py
$ cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && grep -n -A45 '^def _checkout_commit' scripts/sdlc.py
```
