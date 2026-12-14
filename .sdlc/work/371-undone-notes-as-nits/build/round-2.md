Round 2 fixes both kept changes and the nit. Before the fix, all four reviewer examples and the new colon-in-title case failed exactly as reported. After it, 30 of the related landing and seed tests pass by name, and ruff is clean. I haven't run the full suite; the gate runs it next.

**Kept changes** (both point at the same flaw):
- **code, landing.py:384** and **behaviour, landing.py:382:** text before the first `: ` was always read as a path. Now `read_nit_proposal()` rejects a path containing whitespace, a colon or a parenthesis. Such a `→ nit:` reads as naming no path, and its whole text before the weights becomes its title.
  - `nit_unfiled()` then gives "it names no path", so the note is carried as a seed with that reason and never filed.
  - That covers the reviewer's `README.md:12: …`, `README.md and docs/a.md: …` and `README.md (the intro): …`, and the behaviour reviewer's `Tidy the log: say it once`.
  - `Stale comment: …` is caught the same way, since the space in "Stale comment" makes it no path.
  - Four new cases in `test_a_nit_that_cant_be_filed_is_carried_as_a_seed`, which now has nine: `colon-title`, `path-line`, `prose-paths` and `parenthesised-path`.

**Nit:**
- **code, factory.py:10470:** for a Tier 2, `nits_beyond()` now also reads the intent's Approach `Nits taken in:` line after the spec draft's, because the landing retires ids from both places. An id on the Approach line is now named in the seed's question and checked as free by `start`. `missing_nits()` is unchanged: it still reads only the spec draft's Requirements for a Tier 2. New test: `test_nits_beyond_reads_a_tier_2_intents_approach_too`.

Nothing changed in `plan.md` or `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_land.py tests/test_factory_seed.py -k "cant_be_filed or nits_beyond or nit_in_every_shape or undone_nit or offer or claimed_nit or not_taken_in" -n "${SDLC_CPUS:-1}"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .

I fixed the one test that failed the round-2 gate. It was my own new test: `test_nits_beyond_reads_a_tier_2_intents_approach_too` in `tests/test_factory_seed.py` wrote its `entry.md` without naming an encoding. That broke the Windows rule checked by `tests/test_windows.py::test_every_portable_test_names_its_encoding`, which was the only failure out of 6001 tests.

The test's `write_text` now passes `encoding="utf-8"`. The encoding check and the test itself now pass (81 in all), and ruff check and format are clean on the file. I haven't rerun the full suite; the gate runs it next.

Nothing changed in `plan.md` or `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q "tests/test_windows.py::test_every_portable_test_names_its_encoding" tests/test_factory_seed.py::test_nits_beyond_reads_a_tier_2_intents_approach_too
$ uv run --group dev ruff check tests/test_factory_seed.py && uv run --group dev ruff format --check tests/test_factory_seed.py
