VERDICT: PASS

No Critical or Required findings. The gate record (`build/round-1.gate.md`) is green. I read the diff against the intent. I ran no tests myself.

- `CANDIDATE_KEYS` gains `cases`, and `detect_candidates` is its only consumer. `readiness` shows the key as a new `candidates.cases` entry and `complete` is untouched.
- `test_a_task_named_for_evals_is_a_cases_candidate` asserts all three points:
  - `make evals` is listed under `cases`.
  - `build` stays empty.
  - `complete` stays true.
- `skills/setup/drafts.md` steers a paid suite to `[cases]`, shows the task, points to `docs/REFERENCE.md`, and drafts no `[cases]` lines. `test_setup_steers_a_paid_suite_to_cases` checks it. It slices the slow-gate bullet and asserts short tokens, not a long phrase, so a rewrap won't break it.
- `docs/FEATURES.md` has the new `skills' cases` entry and `docs/REFERENCE.md` has the pointer. Both match the spec.
- The reader rule is narrowed in `reviewer-test.md`, `reviewer-code.md` and `.sdlc/REVIEW.md`. It now asks for a quoted missing shape, still treats a refusal that doesn't say how to fix the reply as a CHANGE, and says invented replies alone are no fault.
- `guide/` and `defaults/` are untouched.

## Notes
- NIT: docs/REFERENCE.md:1038: the added sentence left a long, unevenly wrapped line ("reuses its own earlier green build when a patch round's paths, …"), so the paragraph no longer wraps like its neighbours. Rewrap it. {style S low}
- NIT: tests/test_skills.py:1712: the `split("- **")[0]` slice depends on the bullet being followed by another bold bullet. It works today, but a bare slice error would hide a restructure. {tests S low}
- Done well: the change reuses the existing candidate mechanism, so a script fact steers setup and no new question is added. The rule is narrowed with an explicit "name and quote the shape" bar.
