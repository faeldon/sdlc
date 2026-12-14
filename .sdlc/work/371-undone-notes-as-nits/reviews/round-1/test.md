VERDICT: PASS

## Notes

No test gap needs a rework. R1–R6 and R9–R14 each have a test that depends on the new code, R7 rests on the existing `tests/test_land.py` tests (unedited), and R8 on the re-recorded approve goldens.

- NIT: tests/test_factory_decisions.py:181: R10 says neither `--revise` nor `--recheck` offers nits, but only `--recheck` is asserted. The `spec-revise` golden runs with an empty offer, so it wouldn't catch an offer added to a revision; add a `revise=` run here {tests S low}
- NIT: tests/test_prompts.py:112: `raising=False` on the `offered_nits` stub looks left over from before the function existed; without it, a rename would fail at the stub {tests S low}

**Well covered**
- R1 covers all five shapes, and R2 one case per cause, including the question's line.
- R4 reads the held entry back through both `held_entries()` and `nit_entries()`.
- R9 covers a file match, both directory directions, both kinds of claim, an excluded id and an unreadable register.
- R11's revision assertion can't pass by accident: if no new session ran, it would read the first prompt, which holds the offer.
- The `test_factory_depth.py` edit only masks the script's own path (this worktree's name contains "nits"), so the assertion can still fail on the prompt's wording.

**`checks.md`** (not run, judged by reading against the diff). I expect all six to pass now and to fail if their sentence is reverted. Each leaves the tree unchanged, and the multi-word phrases are matched after joining lines and squeezing spaces.
- Approver's "when to propose a nit": sound.
- Spec-writer "takes in offered nits and names them": sound.
- Build skill S2: sound; it also asserts the old "Take in no nit but the group's" sentence is gone.
- Land skill shows and ticks an approver's nit: sound.
- Factory README landing paragraph: sound.
- REFERENCE.md bare `Raised by:`: sound.

**Run**
- The gate record's attempt 2 is PASS, exit 0, `Scope: round`. Its kept tail shows only plugin validation, with no pytest count.
- Attempt 1 read `1 failed, 5995 passed, 62 skipped in 722.43s (0:12:02)`. The failure was `test_the_docs_round_rework_prompt_names_only_doc_paths`, which the test edit above addresses.
- I ran `uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_land.py -k "offered_nits or offers_the or nits_taken_in_beyond or claimed_nit or offers_no_nits or nit_in_every_shape or cant_be_filed or undone_nit"`, which gave `24 passed in 53.48s`.
