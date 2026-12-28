VERDICT: PASS

- FINDING: `spec.md` R5–R7 still describe the old rule (no security read on a sensitive patch round). The code and docs follow D1, and the builder's report says it left the spec alone on purpose. Nothing here fails, but the spec and the code now disagree until the person amends it.

## Notes

`checks.md` has one check, "The docs name the trimmed panels" (R17). It runs five `grep -Ezq … && false` commands over `plugins/factory/README.md` and `tuning.py`, and fails if a removed phrase is found.
- **What I expect:** it passes. This round's README edits reworded the train and patch-round passages and the `check` step row.
- **Old phrases:** none of the four removed ones ("a Tier 2's add the test reviewer too", "and "test" for a Tier 2", "the run's full-depth reviewers read its diff", "the test reviewer at Tier 2") appears in the added lines.
- **Phrase it requires:** "screenshots match the base's" is in a README passage this round didn't touch.
- I read the check and did not run it.

Not run: the whole suite, which is the gate's job.

## Evidence

- **Gate record:** `build/patch-1.gate.md` is PASS with `Scope: round`, exit 0 and `Tree: unchanged`. It ran locally because the gate mirror's workflow file differs from this tree's.
- **Diff read:** I read the round's diff of `patch_round.py`, `landing.py`, the README and `docs/REFERENCE.md`, and traced three cases through the code:
  - **Round you open:** on a sensitive path, `patch_verdicts()` calls `with_security()` on the raised roles, or on the full panel when none raised. `security` is added only while it is in `cfg["reviewers"]`.
  - **Train round building kept lines:** `_train_verdicts()` adds `security` to its kept-line roles plus docs.
  - **Train round that only fixes a red gate:** off a sensitive path it stays unreviewed (`RED_ONLY_WHY`). On a sensitive path it gets `security` alone, because `patch_review_due()` returns due for a sensitive hit and `with_security([], …, True)` supplies it.
- **Question wording:** the patch question and preview wording (`reviewed_by()`) matches the new `security` flag from `patch_offer()`. The two landing clauses, `PATCHED_SAID` and `PATCHED_KEPT_SAID`, match the README and REFERENCE text.
- **Tests I ran, in the foreground, at my core share:**
  - `uv run --group dev pytest -q -n $SDLC_CPUS tests/test_patch_round.py -k "security_read or say_who_reviews"` gave 2 passed.
  - `uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "question or asked or ONE or terms"` gave 102 passed.
- **End-to-end path:** the spec's path for this round is the patch round's reviewer selection and its question and preview wording. The two test runs above drive both, and I found no other command a person would run for it.
