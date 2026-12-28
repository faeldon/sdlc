Patch round 1 now follows your answer to D1: a due patch round that touches a `[review] sensitive` path also gets a security review, as long as the run's reviewer list includes security. The full gate passed afterwards (`factory.py check 651`), with nothing edited since. `spec.md`, `decision.md` and `decisions.md` are untouched, so R5–R7's wording still says the old rule; the code and docs follow D1.

# Patch round 1: 651, reviews run where they can catch something

- BUILT: D1: a due patch round that touches a `[review] sensitive` path gets the `security` reviewer as well as the roles that raised what it builds, while the run's reviewer list includes it. This covers a round you open, a train round building kept lines, and a train round that only fixes a red gate, which gets `security` alone on a sensitive path and still no reviewer elsewhere. The patch round's question and preview, the landing question's train clauses, the README and `docs/REFERENCE.md` say so.

## What I built

**Who reviews** (`plugins/factory/scripts/patch_round.py`):
- `sensitive_hit()` reads which sensitive paths a round touches. `patch_review_due()` takes that result instead of reading it a second time.
- `with_security()` adds `security`, in the usual reviewer order, when the round touches a sensitive path and the reviewer list includes security.
- `no_review_why()` still skips review for a round that only fixes a red gate, but only when it touches no sensitive path. `red_only()` names that case.
- A round you open: the roles that raised what it builds (or the full panel when none did), plus security on a sensitive path.
- A train round: its kept-line roles plus docs, plus security on a sensitive path. A red-gate-only round on a sensitive path gets `security` alone, which is what D1 asked for, so docs doesn't join it.

**What the question says:**
- `patch_offer()` records whether a sensitive path adds security. `reviewed_by()` then says "by code, which raised what it builds, and security on its sensitive path" in the question and the preview.
- The landing question's two train clauses in `landing.py` (`PATCHED_SAID`, `PATCHED_KEPT_SAID`) now say "reviewed by the reviewers that raised what it builds and, on a sensitive path, security". The first adds "none for one that changes no code, or answers a red alone off a sensitive path".

**Docs:** the README's train passage, its patch-round passage and its `check` step row, and the train paragraph in `docs/REFERENCE.md`, now say the same. I also updated the docstrings of `patch_verdicts`, `_train_verdicts`, `train_round_reviewers` and `patch_offer`.

## Tests

- New: `test_a_due_round_on_a_sensitive_path_gets_a_security_read` (`tests/test_patch_round.py`). It covers:
  - a round you open, building a `code` kept line on `src/`: wants `code` and `security`, and the why names the sensitive path;
  - the same with a reviewer list of only `code` and `test`: wants `code` alone;
  - a train round building a `behaviour` kept line: wants security too;
  - a train round that only fixes a red gate: goes to `check`, with `security` missing.
- Extended: `test_the_patch_question_and_preview_say_who_reviews` gains a sensitive-path case.
- Pins updated for the new clauses: `ONE_ASKED` and two marshal question tests in `tests/test_land.py`, plus the ungated one there, and one in `tests/test_train.py`. They failed on the old wording before I changed `landing.py`.

## Each guard breaks its test

Each break was made with Edit, the named test run, the code put back with Edit, and the test rerun green.
- **`with_security()` returning the roles unchanged:** the new test went red at line 1231 (`['code'] != ['code', 'security']`), and the question test went red on the missing "and security on its sensitive path".
- **The reviewer-list check dropped:** the new test went red: "security only while the panel holds it", `['code', 'security'] == ['code']`.
- **`no_review_why()` ignoring the sensitive path:** the new test went red on the red-only round (`('done', [], [])` against `('check', ['security'], ['security'])`).

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_patch_round.py -k security_read`, before the code: 1 failed, at line 1231 (`['code']` against `['code', 'security']`). The question test likewise failed before `reviewed_by()` changed.
- `uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "question or asked or ONE or terms"`: 3 failed on the new pins before `landing.py` changed, then 102 passed.
- `uv run --group dev pytest -q tests/test_patch_round.py tests/test_train_lifecycle.py tests/test_modules.py`: 306 passed.
- `uv run --group dev ruff check .`: all checks passed, after I split four overlong pin lines. `ruff format --check .`: 573 files already formatted.
- `factory.py check 651`: exit 0, run locally. The remote gate couldn't run (exit 75) because the gate mirror's `.github/workflows/gate.yml` differs from this tree's, the same as last round. Ruff was clean, the tests gave 11,057 passed and 94 skipped in 642s, and `claude plugin validate --strict` passed.
