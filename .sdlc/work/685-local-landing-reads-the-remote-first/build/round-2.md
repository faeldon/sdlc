I made the one kept change and the security nit. The full gate passed (remote run 52665523543) and the checks pass with no warnings.

# 685 — round 2 (rework)

## Kept changes

- **docs C1, `behind` missing from the state list:** fixed. The list in REFERENCE.md's new *Starting from the remote's base* paragraph now reads `current`, `ahead`, `behind` under `--check` alone, `pulled` in the run alone, `diverged`, `left`, `unreadable` or `absent`. I rewrapped the paragraph to 100 columns. `checks.md`'s `docs-name-the-landing-pull` has a new line pinning `behind` in that list.

## Nit

- **security, `scripts/closing.py:2594`:** fixed. `landing_pull()` now takes the tip only from the `ls-remote` line whose ref is exactly `refs/heads/<base>`. Before, it took the first line, and `ls-remote`'s pattern also matches any ref ending in those path components, such as `refs/heads/a/refs/heads/main`, which sorts first. No line names the base exactly: `absent`, as before.

## Tests added

- `tests/test_base_pull.py::test_the_landing_reads_the_base_branch_by_its_full_name`: the remote holds a branch `a/refs/heads/main` pointing at a commit this clone lacks, sorted ahead of the real `main`.
  - **Its broken run:** written before the fix, it went red on its assertion, `'behind' == 'current'`: the stray branch was read as the base and close `--check` refused. With the exact-name match it is green.

## Prove it can fail

- **R18:** proved by `checks.md`, now with the new `behind` line.
- **Other requirements:** no new test for any other requirement this round.

## Plan and notes

- `plan.md` is still the scaffold `new` left. I didn't use a plan.
- No `notes.md`.

## Decisions

- No new decisions this round. The three defaults from round 1 stand.

- UNTESTABLE: none
- PERSON: one real close in this repo after an empty commit is pushed to `origin/main` from another clone. `/sdlc:close --check` should show `pull.state: behind` with a refusal pointing to `/sdlc:ship`, and after ship the close should land and push with no `push_failed`. The maintainer runs it.

## Evidence

- `uv run --group dev pytest -q tests/test_base_pull.py::test_the_landing_reads_the_base_branch_by_its_full_name` before the fix: 1 failed, `assert 'behind' == 'current'`.
- `uv run --group dev pytest -q tests/test_base_pull.py` after the fix: 76 passed.
- `sdlc.py accept 685`: passed, no problems, no warnings.
- `ruff check` and `ruff format --check`: clean.
- `factory.py check 685`: static tests 8 passed, remote gate run 52665523543 passed, and `claude plugin validate`'s `✔ Validation passed`.
