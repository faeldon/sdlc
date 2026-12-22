VERDICT: PASS

## Notes

**The kept change is made.** `plugins/factory/README.md` now says `start --for build`, `patch` and `restart` refuse, naming the train. It says `fresh` "leaves its branch where it is, `held` or refused". The wording differs from the quoted edit, but it is accurate against `cmd_fresh()`:
- A change upgraded part way, one stopped at `stage: build`, or one offered a patch round returns `held` before `train_refusal()` is asked.
- Any other change live in a train is refused before `fresh_branch()` can move it.
- The quoted "`held` where a patch round is on offer" would have left out the first two cases.

**End-to-end path.** The four lifecycle files, `tests/test_lifecycles.py`, the feature map, module and factory docs files gave 367 passed. The suite's result for this round is the gate record, `build/round-3.gate.md`: PASS, with `Scope: round`.

**Not repeated by hand.** I did not rerun last round's throwaway-repo trial of the R15 and R16 refusals. The builder reports that this round changed only the README and two docstrings, and the stage lifecycle tests passed.

**`checks.md`**
- *the docs name each table*: I expect it to pass, and I did not run it. `docs/CONTRIBUTING.md` had the *The lifecycle tables* heading and the table and test names when I reviewed round 2. This round's rework did not touch it or `AGENTS.md`. The factory README edit is to the train-refusal sentences, not to the table names.

**Still for the person**
- How GitHub renders the diagrams in `docs/PROCESS.md`.
- The whole suite's time before and after, which I did not measure.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables && uv run --group dev pytest -q -n 1 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_feature_map.py tests/test_modules.py tests/test_factory_docs.py
```
