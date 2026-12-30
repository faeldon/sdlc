I've moved a release's and a record's landing out of `scripts/closing.py` into `scripts/land_release.py` and `scripts/land_record.py`. The full gate passed through `factory.py check 690` (ruff, the static tests, the suite and `claude plugin validate --strict`). Nothing is committed.

## Slices built

**1. The move.** A script outside the repo did the move, so no body was retyped by hand.
- Lines 4497–5251 became `land_release.py`: 32 names, 787 lines. Lines 5252–6149 became `land_record.py`: 46 names, 934 lines.
- Each of the 19 names the moved code shares with close (`_main_lock`, `_refuse`, `_emit`, `_push_change`, `_git_bytes` …) is now read as `sdlc.closing.<name>`.
- `closing.py` went from 6,402 to 4,748 lines. It lost three imports it no longer used and keeps no copy or alias of what moved.
- Nine hand-wrapped `# fmt: skip` lines went over 100 columns once the prefix was added, and I rewrapped them. The syntax tree didn't change.
- `sdlc.py` has `_load_land_release()` and `_load_land_record()` beside `_load_closing()`. Its calls and `retro.py`'s now point at the new modules, and the entry names are unchanged.

**2. The written contract.** `closing.py`'s docstring has a new paragraph on the ways of landing. Every entry takes its holder, goes one step on (or with `check_only` says what that step is), prints one report and gives the exit code. A release's or a record's entry gives None when the landing turns out to be local. A change's never does, because `_through_pr()` has already chosen by then. Each new module's docstring says only what is its own.

**3. Guards widened to the new files, and new ones added.**
- **Where code lives and how it loads (`test_modules.py`):** both modules get their named entries, a place in `SDLC_BOUND` and `PAIRS`, rows in the tests for live binding, nothing read while loading, and docstrings. The git-environment and register tables are repointed to the new files.
- **New tests in `test_modules.py`:**
  - `test_every_name_read_through_a_core_module_exists`: the test the intent asked for, catching a read like `sdlc.closing._nope`.
  - `test_no_name_is_defined_twice_across_the_landing_ways`.
  - `test_the_docs_point_to_the_landing_modules`.
  - The 100-line cap now covers all three files, and the test shows it biting on a function planted in each.
- **The push guard (`test_skills.py`):** it reads both new files (`CORE_SOURCES`). A new test shows it catching a third push, or a new caller of the forced push, planted in either file.
- **The lifecycle tests:** the readers are tied to `land_release`/`land_record` by module, and `of_a_record()` is gone. Every stand-in that patches a moved name is repointed, including the two whose name is held in a variable.
- **Script lists:** both files are added to the lists in `test_sdlc.py`, `test_work_folder.py`, `test_windows.py`, `test_feature_map.py` (`land_record.py` writes `Sdlc-Counted`) and `test_factory_depth.py`.
- **Config and docs:** `.sdlc/config.toml`'s `[review] sensitive` names both files. AGENTS.md (*Modules loaded by path*, the release paragraph, the push rule) and CONTRIBUTING.md's Layout have been updated.

## Proof of the move (not kept in the suite)

- **The move script** (`/tmp/b690/prove.py`) compares the base commit's `closing.py` with the three new files. Each of the 78 moved names is in exactly one new file, and its syntax tree matches the old one, docstrings included, once the prefix is removed. The 234 names that stayed are unchanged. Comments match in order. Result: 0 faults. When I changed `OTHERS_LISTED` from 50 to 51 the script reported a fault, and it was clean again after I put it back.
- **Old proposals still finish.** In a temporary test, since deleted, the base commit's scripts proposed a release, a retrospective and a setup refresh. After a merge on the fake GitHub, the new code finished all three: the release was tagged with its approved notes, and each record was finished with its record cleared. 3 passed.
- **Test ids:** I compared the collected test ids before and after (11,096 → 11,855; most of the gap is `test_skills.py`, which couldn't collect in my scratch copy of the base until I made it a git repo). Only additions differ. `of_a_record()` was a helper, not a test, so no id disappeared.

## Each requirement broken on purpose
- **The move is exact:** `OTHERS_LISTED` set to 51 made `prove.py` fail with `AST OTHERS_LISTED`. Restored, it passes.
- **The new name-existence test:**
  - `sdlc.closing._seen` changed to `_seenx` in `land_record.py` turned it red with `{'land_record.py': ['closing._seenx']}`.
  - `land_record._record_pr` changed back to `closing._record_pr` in `sdlc.py` turned it red with `{'sdlc.py': ['closing._record_pr']}`.
  - Both restored, it passes.
- **`[review] sensitive` names both files:** removing `scripts/land_record.py` from `.sdlc/config.toml` turned `test_the_landing_code_is_reviewed_in_depth` red. Restored, it passes.
- **No name defined twice, and the push rules:** planting `_seen = None` and a `sdlc.closing._push_change()` call in `land_release.py` turned `test_no_name_is_defined_twice_across_the_landing_ways` red (`('land_release.py', '_seen')`) and `test_only_the_named_steps_push` red (an extra caller). Both restored, both pass.
- **The 100-line cap:** the test itself plants a 101-line function in each of the three files and sees it caught. No code had to be broken.
- **Docstrings and docs pointers:** these tests were red before the text was written: "lacks tests/test_modules.py" and "doesn't name land_release.py".

## Tests run
- `tests/test_modules.py`: 226 passed (227 with the defined-twice test added since).
- `test_skills.py -k "push or release or record"`: 44 passed.
- `test_record_lifecycle.py`, `test_release_lifecycle.py`, `test_release.py`: 179 passed, 2 skipped.
- `test_record_pull_request.py`, `test_release_pull_request.py`, `test_register_github.py`, `test_register_move.py`: 423 passed, 3 skipped.
- `test_sdlc.py`, `test_work_folder.py`, `test_windows.py`, `test_feature_map.py`, `test_factory_depth.py`, `test_round_gate.py`, `test_git_reads.py`, `test_pr_reading.py`: 1229 passed, 1 failed (an AGENTS.md line over 100 columns, since fixed). That test wasn't rerun on its own afterwards; the full check that passed includes it.

## `notes.md`
- Two `- [ ]` lines to file, as the intent asks:
  - The seed for a change's pull request and direct landing as a module, with what this reading found: about 190 call-backs, and which names stay.
  - The bug where `_check_direct()` leaves out the `register` step that `_finish_direct()` takes.
- Two findings:
  - `_others_commits()` stays in `closing.py` because both new modules share it.
  - Why the new modules aren't added to `test_the_docs_point_to_the_new_modules` (the decision below).

- DECISION: [default] Leave the two new modules out of `test_the_docs_point_to_the_new_modules` and check their docs pointers in a test of their own? Going ahead with that unless told otherwise.
  - OPTION: a test of their own — AGENTS.md's push rules keep naming `_propose_release()`, `_push_record()` and the rest, which `test_skills.py` holds; the new modules escape the "AGENTS.md names none of their functions" half of the old test
  - OPTION: add them to the existing test — the same row the register modules have; AGENTS.md's push invariant would have to stop naming the functions `tests/test_skills.py` pins
  - WHY: the push rule names its callers on purpose, and the intent keeps the push contract where it is

- UNTESTABLE: none

## Evidence

- `uv run --group dev python /tmp/b690/prove.py`: "moved 78 names (32 release, 46 record); stayed 234; faults 0", exit 0. With `OTHERS_LISTED = 51` it gave "AST OTHERS_LISTED … faults 1", exit 1.
- `pytest -q tests/test_modules.py`: 226 passed.
- `pytest -q tests/test_skills.py -k "push or release or record"`: 44 passed.
- `pytest -q tests/test_record_lifecycle.py tests/test_release_lifecycle.py tests/test_release.py`: 179 passed, 2 skipped.
- `pytest -q tests/test_record_pull_request.py tests/test_release_pull_request.py tests/test_register_github.py tests/test_register_move.py`: 423 passed, 3 skipped.
- `pytest -q tests/test_sdlc.py … tests/test_pr_reading.py`: 1229 passed, 1 failed (`test_agents_md_fits_100_columns`); after the AGENTS.md rewrap, `awk` shows no new line over 100 columns, and the full check passed.
- The temporary `tests/test_zz690_scratch.py`: 3 passed, then deleted.
- `pytest --collect-only` diff of the base copy against this tree: only `>` lines.
- Each broken run above went red on its assertion, and after the restore the four tests passed together (4 passed).
- `ruff check scripts tests`: all checks passed. `ruff format --check`: 226 files already formatted.
- `git grep` for `register_github.py` and `closing.py` in the docs, and for `Specified: scripts/closing.py` and `Sdlc-Counted` in `docs/FEATURES.md`: no other doc lists the modules or places release or record code in `closing.py`.
- `factory.py check 690`: "Validation passed", then on a second call "this code already passed an earlier check (2026-12-30T12:36:12Z) … nothing ran".
