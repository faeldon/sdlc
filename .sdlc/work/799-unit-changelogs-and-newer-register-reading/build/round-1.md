I fixed both faults, test first. The full gate (`factory.py check 799`) passed with no code edited after it. The work is uncommitted, as the landing expects.

## Slices

**1. `{name}` in a unit's changelog** (`scripts/sdlc.py`)
- `_resolve_units()` now replaces `{name}` with the unit's name in each named unit's `changelog`, whether the unit names its own or takes `[release]`'s. It is a plain text replacement, so any other brace stays as written. A changelog without `{name}` and a repo with no units work as before.
- `_add_section()` now returns why it failed, or nothing. When the file can't be read or written, it calls `_restore_release()` first, as `_after_bump()` does, and returns the reason. A missing folder is reported, never created. Both the local release and the pull-request release already turn that reason into a `changelog failed: …` refusal.
- Tests added in `tests/test_release_units.py`:
  - `test_a_changelog_s_name_is_the_unit_s[release|unit]`: `config` shows `logs/writer/{x}.md`, and a unit without `{name}` is unchanged.
  - `test_each_unit_writes_its_own_changelog`: with `CHANGELOG-{name}.md`, each unit gets its own file holding only its own notes under its plain version. No file named literally `CHANGELOG-{name}.md` is made.
  - `test_a_changelog_that_can_t_be_written_leaves_main_as_it_was`: with `units/{name}/CHANGELOG.md`, the release is refused with `changelog failed: …`. The checkout is clean, no tag or commit is made, no `units/` folder is created, and a second run gets the same refusal rather than one about uncommitted changes.

**2. The newer reading of the register wins** (`scripts/register_github.py`)
- `fresh()` now takes its timestamp, to the microsecond, before it asks GitHub, and saves that as `checked` and `tried`.
- A new helper, `_newer()`, runs under the lock before the save. If the copy is whole and its `checked` is later than this reading's start but not in the future, the copy is left as it is, `wrote` included. The caller still gets its own reading.
- A missing, damaged, future-dated or unreadably dated copy never blocks a save. The lock still never wraps a call to GitHub, and the file keeps its shape.
- Tests added in `tests/test_register_github.py`:
  - A new case in the existing two-updates test, `[fresh, newer fresh]`: a second reading runs entirely after the first's listing, against a GitHub that no longer has issue 3. The first saves last, and the copy keeps `[1, 2]`.
  - `test_a_copy_no_reading_could_have_left_never_blocks_a_save[stamped in the future|damaged|stamped unreadably]`: a copy written during the listing that fits one of those three is saved over.

## Each fix broken on purpose
Every break was undone with Edit and the test rerun green.
- **`{name}` filled:** I made the replacement a no-op. Both `test_a_changelog_s_name_is_the_unit_s` cases failed their assertion (`'logs/{name}/{x}.md' == 'logs/writer/{x}.md'`). `test_each_unit_writes_its_own_changelog` also went red, on a `FileNotFoundError` because `CHANGELOG-reader.md` was never written: that shows the behaviour, but it is not an assertion.
- **Changelog failure puts files back:** I removed the `_restore_release(rel)` call. `test_a_changelog_that_can_t_be_written_leaves_main_as_it_was` failed its assertion (`'M reader/pkg...iter/pkg.json' == ''`).
- **Timestamp taken before asking GitHub:** I moved it to after the listing. `[fresh, newer fresh]` failed its assertion, with holder 3 saved.
- **Newer copy kept:** I changed `if _newer(...)` to `if False and _newer(...)`. `[fresh, newer fresh]` failed its assertion.
- **Future-dated copy:** I dropped `<= _now()`. `[stamped in the future]` failed its assertion.
- **Damaged copy:** I dropped the `_whole()` check. `[damaged]` first failed on the test's own read, so I added an `isinstance(kept["holders"], list)` assertion, and it then failed on that.
- **Unreadable date:** I read it as now (`or _now()`). `[stamped unreadably]` failed its assertion.

## Docs
`docs/REFERENCE.md` now says, in the units section, that a `changelog` holding `{name}` is each unit's own file, and that a changelog that can't be written fails the release and puts every file back. The register section now says the copy keeps the reading that asked GitHub later. The `register_github.py` module docstring and `fresh()`'s docstring say the same.

No `plan.md` or `notes.md` was written, and no decisions were raised.

- UNTESTABLE: none

## Evidence
- `uv run --group dev pytest -q tests/test_release_units.py -k changelog` before the fix: 4 failed. After: 4 passed.
- `uv run --group dev pytest -q tests/test_release_units.py`: 36 passed.
- `... tests/test_release_units.py tests/test_release.py -k changelog`: 15 passed.
- `... tests/test_register_github.py -k "two_updates or never_blocks"` before the fix: 1 failed (`[fresh, newer fresh]`), 8 passed.
- `uv run --group dev pytest -q tests/test_register_github.py` after the fix: 206 passed.
- The targeted run of the 807 and 799 register tests after the proofs: 12 passed.
- Each broken run above, by name, showed the failure quoted.
- `ruff check` and `ruff format --check` on `scripts/` and `tests/`: clean.
- `git grep` for `{name}`/changelog/unit and for `sdlc-register.json`/register's copy across `README.md` and `docs/` found the REFERENCE.md passages, both updated. FEATURES.md and CONTRIBUTING.md still hold true.
- Searching `scripts/` for readers of `checked` found nothing that expects whole seconds: they all use `fromisoformat` or `_at()`.
- `factory.py check 799`: the full gate passed and `claude plugin validate` reported "Validation passed". A second call said the code had already passed and ran nothing.
