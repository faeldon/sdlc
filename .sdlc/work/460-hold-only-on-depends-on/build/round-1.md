Change 460 is built and left uncommitted: only a `depends_on:` wait now holds a change for another (or a path git couldn't read). An overlap in the same code is still measured and named in the question, with `yes` offered first. The full gate passed: 7061 tests, 87 skipped, ruff clean, and both plugins validate.

**Plan.** I wrote `plan.md` after reading the hold code (`plugins/factory/scripts/holding.py`), its tests and the docs. I updated it once, for one departure. The spec's inner `where()` became `_overlaps(ws, closed)`, a helper next to `wait_text()` that both clauses of the question share. It words each group of overlaps on its own, so an overlap that isn't the same code is still called `not in the same code` (R6).

**Slices.** Each one was red for the expected reason before its code, then green.
1. **The rule (R1–R3):** `waits_on()` sets `hold` only for `depends_on` or an unread path. The same code still lists its functions on `touched`, so the measure is unchanged.
2. **The question's words (R4–R6):** a new `same_code(wait)` lists the functions an overlap reaches, and the question uses it. An overlap with no `depends_on:` reads "…, not yet closed, in the same code as 288-open-one's named_fn: the landing train absorbs that", with `yes` first and the hold typed. A seed's question reads the same. With a `depends_on:` wait the hold comes first, and the "It also overlaps …" sentence says which overlap is in the same code. The R5 test passes unedited.
3. **The release (R7–R9):** `release_state()` now counts only new waits that hold. A new overlap, same code or not, no longer spends the person's yes and stops nothing; the preview shows it as the run starts. A new `depends_on:` id or an unread path still stops the release. `SEEN:` now lists same-code overlaps too, and the record's format is unchanged.
4. **Where the rule is read (R10):** I rewrote the docstrings, three paragraphs of the factory README plus its `runs/held.md` row, and three passages of the build skill. `checks.md` has one section, *The hold rule where it is read*, made only of `grep -qF` lines. Its block exits 0.

**Tests in `tests/test_holding.py`:**
- **Rewritten:**
  - `test_a_hold_is_offered_only_for_depends_on` (R1)
  - `test_an_unread_path_holds_and_a_deleted_one_is_measured` (R2)
  - `test_a_mixed_wait_holds_only_on_depends_on` (R6)
  - `test_seen_names_every_overlap_the_yes_saw` and `test_a_mixed_wait_releases_once_the_holding_change_closes` (R9)
- **New:** `test_a_same_code_overlap_asks_yes_first_and_says_so` (R4).
- **Release cases (R7, R8):** `new edits wait` now starts, and I added `new same-code wait` and `new depends_on wait`. The `all closed` case also calls `release_state()` with one unread wait and one same-code wait, and only the unread one is named.
- **R3:** three measure tests now expect `hold` to be `False`.

**Named runs:**
- 6 R1–R3 tests: red (5 failed), then 6 passed.
- 3 question tests: red (2 failed, R5's passed); 6 passed after the fix, three existing question tests added.
- 13 release and `SEEN:` tests: red (5 failed), then 13 passed.
- `test_holding.py`, `test_modules.py` and `test_skills.py`: 824 passed.
- `test_holding.py`, `test_factory_seed.py` and `test_supervisor.py`: 191 passed.

`autopilot.py` is untouched: autopilot never reads `waits_on()`, as the spec found. Nothing was left in `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_holding.py -k "carries_its_overlap or offered_only_for_depends_on or read_against_the_fork or diff_config_changes or unread_path_holds or shown_with_its_measure"
$ uv run --group dev pytest -q -n 4 tests/test_holding.py -k "same_code_overlap_asks_yes_first or mixed_wait_holds_only_on_depends_on or small_overlap_asks_yes_first or held_question or preview_names_each_wait or nothing_waiting"
$ uv run --group dev pytest -q -n 4 tests/test_holding.py -k "released_hold_starts_only or seen_names_every or mixed_wait_releases"
$ grep -qF 'true for `depends_on` alone' plugins/factory/scripts/holding.py && grep -qF 'only for a `depends_on:` wait' plugins/factory/skills/build/SKILL.md && grep -qF 'only for a `depends_on:` wait' plugins/factory/README.md && grep -qF 'a new overlap stops nothing' plugins/factory/skills/build/SKILL.md && grep -qF 'a new overlap stops nothing' plugins/factory/README.md
$ uv run --group dev pytest -q -n 4 tests/test_holding.py tests/test_modules.py tests/test_skills.py
$ uv run --group dev ruff check plugins/factory/scripts/holding.py tests/test_holding.py && uv run --group dev ruff format --check plugins/factory/scripts/holding.py tests/test_holding.py
$ uv run --group dev pytest -q -n 4 tests/test_holding.py tests/test_factory_seed.py tests/test_supervisor.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 460
```
