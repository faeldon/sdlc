
Resolved from the code:
- **Open question 1 (refuse outright, or fall back when nothing changed?)**: refuse outright. The record holds each shell call's command, exit, stages and output tail, and nothing about the tree between calls. `session_calls()` reads shell calls alone, so an `Edit` tool's write isn't in it.
- **Open question 2 (own words, or own cause?)**: reuse `_wrong()`'s piped branch. Its words start with `CITED_PART_RUN`, which `MEND_MARKERS` (factory.py:11038) maps to `part-run`. A new cause would also need `MEND_CAUSE_NAMES` and the retrospective to learn it.
- **The constraint "no citation that passes today on a green producer's own told exit may start failing"**: I read it as a citation whose latest run tells green (R2). Read literally of any earlier run, it would forbid the bug fix itself.
- **"Judged by its producer's own exit when the stage exits tell it" (Outcome 2)**: the capture records only the final pipeline (607 R1), so a pipe before it is never told and is always refused.
- **Nits**: I took 2026-12-26-38, -39, -40 and -41, all four of which the intent names in its Problem (R4, R5–R6, R7, R8). None was left. The bug 2026-12-26-42 is the intent's `fixes:`, not a nit, so it isn't on the Nits line.

Left for the person:
- **How wide R1 reaches.** As drafted, the latest call decides for every untold run, masked by `;` or `||` or a red `&&` as well as piped. This is the shape the intent's *Adds or removes* names, but wider than the Outcome's piped-only bullet. Narrowing to piped only is one condition in `_expected_run()`, and leaves `X || true` after a green `X` passing.
- **The builder and resolver prompts are unedited.** A builder that reruns a green command piped or masked now spends a mend. One sentence in `agents/builder.md` and `agents/resolver.md` ("the latest run of a cited command decides") would prevent it, at the cost of a prescription the refusal's words already make.
- **The whole-call and whole-pipe rules are left as they are.** `pytest -q | tail -5 && ruff check .` cited whole, and `pytest -q | tail -5` cited whole in a session with no stage exits, still pass on a red `pytest` (550 R7, 607 R8). Closing either changes what those changes decided. It is a candidate seed, not part of this change.
- **The parallel-run residual.** Two identical piped commands sent in the same message could end out of order, and the reader pairs lines by position. `_agrees()` catches pairings whose exits disagree. Exact pairing would need the call's id passed to `command-run`, which the harness doesn't do today.
