The kept change and the nit are both done. This round touched only the change's `checks.md` and one test; no product code changed.

**Kept change**
- **KEPT, `checks.md` greps that a rewrap could fail:** *The skills name a timeout* now joins each file's lines and squeezes its spaces before it looks for `timed out and at what limit` and `Timed out: <name>`.
    - **Same weakness, other section:** I gave *The limit is documented* the same treatment for `within 300 seconds` and the three `Timeout: 600` greps. In `templates/checks.md` and `builder.md`, the squeeze also drops the `>` quote marks. `^timeout = 300 …` stays a one-line grep, because it matches a config line in a code block that is never rewrapped.
    - **Tried on a scratch copy:** both checks passed on the files as they are. They still passed with four of the phrases broken across lines: one each in the build `SKILL.md`, the factory README, `templates/checks.md` and `REFERENCE.md`. Both failed once a phrase from each was removed.

**Nit**
- **R11's real-failure sentence, word for word:** `test_a_rebased_change_runs_its_checks_again_before_its_review` in `tests/test_land.py` now compares the whole `problems` list with the exact sentence, `: ship it by hand` included.
    - **Why not `tests/test_train.py:1469`:** the spec says that stacked-failure test must keep passing unedited. The sentence comes from `land_verdict()`, which the `test_land.py` test reads directly.
    - **Broken run:** I dropped `: ship it by hand` from the failure branch in `landing.py`, and the test failed on that comparison. I put the text back, and it passes again, as does the untouched stacked-failure test.

I didn't rerun the full suite this round. `plan.md` is unchanged, there is no `notes.md`, and I raise no decisions.

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py::test_a_rebased_change_runs_its_checks_again_before_its_review tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
$ uv run --quiet --script scripts/sdlc.py accept 529
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
```
