# Build report: 771, round 1

On a GitHub-issues register, the `Close` commit now records a fixed bug's severity, report date, origin and paths from its entry on GitHub, including when a rerun comes after the bug's issue was retired and closed. The retrospective fills in a past line's `unknown` values the same way. When it can't fill them, it says how many bugs are still unknown and why. The full gate (`factory.py check 771`) ran to its last step, `claude plugin validate --strict`, which passed. Nothing is committed.

## Slices

1. **Looking up an entry on GitHub.** `register_github.entries_of(home, ids)` gives each id's entry, open or retired. It reads only a member's newest mark, by the same rule as `history_of()`.
   - It asks GitHub nothing when the reading the close just made (under five minutes old) holds every id.
   - Otherwise it makes one listing of the issues of any state.
   - When GitHub can't answer it raises `OSError`. An id with no entry on GitHub is left out.
2. **Close.** `closing.fix_trailers()` takes an optional `report`.
   - On issues it asks `entries_of()` first, then falls back to the old search of git history.
   - A failed read or a missing entry still records `unknown`, and `report["fixes_unknown"]` names the ids and why.
   - Both callers pass their report: close's own step and the pull-request path in `land_change.py`.
   - The mapping from an entry to its four fields is now one pure function, `fix_fields()`.
3. **The retrospective.** `retro.fixed_bugs(home, recs)` is the one place it reads a fixed bug's details.
   - It fills each `unknown` (or missing) detail in place from GitHub and never replaces a recorded value. It asks GitHub once per command, and only when the register is on issues and some fix holds an `unknown`.
   - It runs on the window's changes (read first by the rework links), on all history (the escape rate and its version split) and on the list `rework_splits()` reads.
   - On issues, `bugs.unknown_details` gives `{count, why}`. When the count isn't zero the report adds a sentence saying the bugs reported, the days to fix, the escapes and their rates, and the declared rework are lower bounds.
   - With the register in a file the key is absent and nothing is asked, so the output is as before.
4. **Docs.** The `Sdlc-Fixes:` paragraph and the retrospective's bug keys in `docs/REFERENCE.md`, `skills/close/SKILL.md` (it now relays `fixes_unknown`), `skills/retro/SKILL.md` (`unknown_details`), and `register_github.py`'s module docstring.

## Tests added, each broken and seen to fail

- **Each way of landing records the bug from GitHub** (`test_a_close_on_issues_records_the_bug_as_its_entry_held_it`, local, pr and direct): I forced `on_issues = False` in `fix_trailers`, and it failed on the trailer assertion (`severity=unknown…`).
- **A rerun after the bug was retired** (`test_a_close_rerun_after_the_bug_is_retired_still_records_it`, a stop at every register write): I changed the listing to `every=False`. It failed at stop 6, after the retirement. `test_a_fixed_bug_is_read_by_id_open_or_retired` failed too, on `assert 0 > 0`.
- **No extra read when the close's own reading holds the entry**: I disabled the cache path, and `test_a_fixed_bug_is_read_by_id_open_or_retired` failed on "the reading just made held it", `4 == 0`.
- **GitHub unreadable at close** (`test_a_close_that_can_t_read_the_bug_records_unknown_and_says_why`), and **an entry that isn't there** (`test_a_bug_github_holds_no_entry_for_is_unknown_and_said`): I turned off setting `fixes_unknown`, and both failed with `KeyError: 'fixes_unknown'`. `test_entries_of_raises_when_github_can_t_be_read` covers the raise.
- **A past `unknown` is filled in** (`test_a_past_unknown_fix_is_filled_from_its_entry_on_github`). I broke each of the three places it is read:
  - with the fill assignment replaced by `pass`, `fixed` came out `{'unknown': 1}`;
  - with the fill on all history removed, the rate's escapes were `0 == 1`;
  - with `retro()`'s fill on the window removed, it failed on "002 reworks 001 through the bug", `0 == 1`.
- **Unreadable at the retrospective** (`test_a_fix_github_can_t_fill_is_counted_and_said`): I removed `left += 1`, and it failed on the count, `{'count': 0, …}`.
- **A file register asks nothing** (`test_a_file_register_s_unknown_fix_asks_github_nothing`): I disabled the backend guard, and it failed on its assertion.

Every break was put back with Edit and the tests rerun green. One existing test, `test_retro_counts_no_bugs_as_nothing`, compares the whole bugs dict; it showed the key must be absent on a file register rather than `None`, and I changed the code to match.

`plan.md`: none written. `notes.md` has two unticked items: the fill on the list `rework_splits()` reads (its `by_version`) has no broken run, because the fixture doesn't reach the version horizon; and no test runs a train on issues, which goes through the same `ship`/`close` path as a direct landing.

- PERSON: Outcome "in this repo that covers all 23": after landing, run `sdlc.py retro` against live GitHub and check that `bugs.unknown_details.count` is 0, the maintainer.

## Evidence

- `uv run --group dev pytest -q tests/test_register_github.py -k "held_it or rerun_after or can_t_read_the_bug or by_id_open or entries_of_raises"`: 4 failed before the code, on `severity=unknown` (the three landings and the rerun); 7 passed after.
- `uv run --group dev pytest -q tests/test_bugs.py -k "past_unknown or can_t_fill or asks_github_nothing"`: 3 failed before the code (`KeyError: 'unknown_details'`, `{'unknown': 1} == {'high': 1}`); 3 passed after.
- Each broken run above was run by name, with the assertion output quoted.
- `uv run --group dev pytest -q tests/test_register_github.py tests/test_bugs.py tests/test_archive.py -n 6`: 520 passed. Over the seven affected files (`test_bugs`, `test_retro`, `test_retro_hosts`, `test_modules`, `test_register_github`, `test_archive`, `test_skills`): 2044 passed and 1 failed (the whole-dict test above). After the fix, `tests/test_bugs.py` alone: 122 passed.
- `uv run --group dev ruff format scripts tests` and `ruff check scripts tests`: clean after fixing one SIM102 and one E501.
- `uv run --quiet --script …/factory.py check 771`: ran to its last step, `claude plugin validate --strict`, which printed `✔ Validation passed`.
- `git grep -n "Sdlc-Fixes"` over `docs`, `skills` and `README.md`, and `git grep -n "retired_ever\|history_of()"`: the places that restate these are brought in line (REFERENCE ×2, the close and retro skills, the module docstring). `docs/FEATURES.md`'s `Sdlc-Fixes` row is still true and is unchanged.
