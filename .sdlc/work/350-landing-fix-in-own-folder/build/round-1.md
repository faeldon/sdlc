A landing fix whose only edit is to one of the change's own documents now counts as a fix. `land-fix --commit` amends the edit into the change's commit, the message says `Fixed while landing`, and the train goes on to the gate. Edits that touch only run records still stop as before. All work is uncommitted.

**Built, as two slices (plan in `plan.md`):**
1. **Which edits count** (`plugins/factory/scripts/landing.py`):
   - A new `FIX_DOCS` list holds `checks.md`, `spec.md`, `plan.md` and `intent.md`.
   - `cmd_land_fix()`'s `--commit` now counts an edit or a new file at those four paths, directly in the change's folder. Nothing else in the folder counts: not `runs/`, `build/`, `reviews/` or `decisions.md`.
   - `_amend_record()` already stages the whole folder, and `_say_fixed()` writes the commit message as it does for any other fix.
   - The refusal from `_not_already_made()` now reads "the builder changed nothing but the change's run records", which keeps each line under the 160 characters the tests allow.
   - I updated the docstring to match.
2. **The changed `checks.md` path:** no new code. A fixed `checks.md` no longer matches the `checks_sha` the person's yes covered, so the train's existing `checks` step (the read-only list, then the approver's `CHECKS: HARMLESS`) runs before any `accept`.

I also added one sentence each to `plugins/factory/README.md` and `plugins/factory/skills/land/SKILL.md` saying what counts as a fix.

**Tests added:**
- `tests/test_land.py::test_a_fix_to_the_changes_own_documents_is_a_fix`, run with an existing `intent.md` and with a new `plan.md`:
  - With only `runs/`, `build/` and `decisions.md` changed, the fix is still refused with the new wording, and nothing is amended.
  - Editing the document amends it into the single commit with `Fixed while landing (land-1): …` and leaves a clean tree.
- `tests/test_train.py::test_a_train_fix_that_removes_a_check_reaches_the_gate`: a stored fix removes one section from change one's `checks.md`.
  - The loop runs `fix`, then the gate, then `checks` (the approver is asked once, for that change only), then the review.
  - Both changes land, with none ejected or stopped. Change one's own commit holds the shorter `checks.md` and the `Fixed while landing` line.

I saw both new tests fail with the `FIX_DOCS` line emptied out (2 failed and 1 failed), then pass once it was back.

**Named runs:**
- `tests/test_land.py -k fix`: 16 passed.
- `tests/test_train.py -k "fix or checks"`: 18 passed.
- skills, feature-map and nothing-local invariants: 537 passed.
- ruff check and ruff format --check on the three changed Python files: clean.

**Changes to `plan.md` after the build:** test 1 uses `intent.md` and `plan.md` instead of `checks.md` (the train test covers `checks.md`), and the docs edit is listed.

**`notes.md`:** nothing left.

- DECISION: [default] Which documents count as a fix: the four the Approach names, directly in the folder. Going ahead with the four unless told otherwise.
  - OPTION: the four named (`checks.md`, `spec.md`, `plan.md`, `intent.md`) — exact, and a new run record can't be counted by mistake; any other document added later needs adding to the list
  - OPTION: any tracked file in the folder outside `runs/`, `build/`, `reviews/` and `decisions.md` — covers future documents; a new run-record file would read as a fix
  - WHY: the intent's constraint never to count the landing's own records as the fix
- DECISION: [default] Keep `spec.md` in `FIX_DOCS`, but the builder's session still stops at the `runs/edited.md` stop when it edits `spec.md` (it is `WATCHED`: no agent may edit the approved spec), so a landing fix to the spec still won't go through. The docs name only the other three. Going ahead unless told otherwise.
  - OPTION: keep `spec.md` as a protected file — no agent edits an approved spec; a spec fix at landing still needs the person
  - OPTION: let a `land-fix` session edit `spec.md` — the intent's outcome holds for the spec too; it weakens the rule that no agent may edit the approved spec
  - WHY: the "no agent edits an approved spec" rule in AGENTS.md outweighs the intent naming `spec.md`

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_land.py -k "fix" -n 4
$ uv run --group dev pytest -q tests/test_train.py -k "fix or checks" -n 4
$ uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py -n 4
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py
