## Builder report: round 1 of 357, setup-retired-factory-keys (revised)

The build is done and the one failure from my full run is fixed. The full `factory.py check 357` finished with 1 failed and 5733 passed. I fixed that failure and reran its test file by name, but did not rerun the whole suite; the gate will. All changes are left uncommitted.

**The failure.** `tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[_resolve_trunk-39]` limits how many test files a change to `_resolve_trunk` selects to 39; mine made it 40. The cause was my R4 test in `tests/test_setup_lifecycle.py`: it called `sdlc.load_config()` directly, which reaches `_resolve_trunk`. The "no base branch" case now builds a separate repo whose only branch is `trunk`, with no remote, and checks that `drift()` on it reports no factory entry. It no longer calls `load_config` or names `_TRUNKS`. The selection for `_resolve_trunk` now matches the main checkout's file for file.

**Slices built**
1. **Factory (R1, R9, R10).** `plugins/factory/scripts/factory.py` now has `DEPRECATED_KEYS` and `key_line()`. `_machine()`'s warning comes from a new `_gate_jobs_warning()`. It names `.sdlc/factory.toml on <base>`, the line number and the line as written, `[machine] slots` and `1.16.0`. When the value is the default, it says removing the line changes nothing.
2. **Core (R1–R7).** `scripts/sdlc.py` now has:
   - `FACTORY_KEYS`, and its own copy of `key_line()`.
   - `_factory_text()`, which reads the file as bytes so line numbers and the exact-removal check stay correct.
   - `_factory_removed()` and `_factory_state()`.
   - `_factory_drift()`, called from `drift()`. It reports a key as `deprecated` while the plugin is older than its `until`, and as `breaking` after.
   - `proposed` only when the checkout is on the base branch.
   - `setup_uncommitted()` lists `.sdlc/factory.toml` only for an exact removal of a listed key's line.
3. **Skill (R8).** `skills/setup/drafts.md` drafts a `factory` entry's `proposed` as a diff, or shows only its `fix` when there is none. Step 5 of `skills/setup/SKILL.md` writes it as approved. No new command or WAIT was added.
4. **Docs.** `docs/REFERENCE.md` gets a `deprecated` table row and a paragraph in *After an update*. The factory README's `gate_jobs` line now mentions `1.16.0` and setup. AGENTS.md's factory paragraph now lists core's new read of `factory.toml`.

**Tests added**, all named as in the spec:
- **`tests/test_machine.py`:**
  - `test_gate_jobs_warning_names_the_file_and_line` (R9)
  - `test_factory_keys_match_the_factorys` (R1)
  - `test_key_line_copies_agree`, 8 cases (R10)
- **`tests/test_setup_lifecycle.py`:**
  - `test_a_deprecated_factory_key_is_reported` (R2)
  - `test_a_retired_factory_key_is_breaking` (R3)
  - `test_no_factory_key_reports_nothing` (R4)
  - `test_a_changes_factory_toml_is_never_read_for_the_base_branchs` (R5)
  - `test_setup_proposes_removing_only_the_keys_line` (R6)
  - `test_a_removed_factory_key_waits_only_for_its_commit` (R7)
- **`tests/test_skills.py`:** `test_setup_drafts_a_factory_key_removal` (R8)

Each new test failed first for the expected reason, the missing names or no entries.

**Test runs:**

| Files | Result |
|---|---|
| setup_lifecycle, machine, skills, defaults (before the fix) | 842 passed |
| feature_map, modules, windows, nothing_local, hand_gate | 500 passed |
| round_tests, setup_lifecycle (after the fix) | 135 passed |

`ruff check` and `ruff format --check` are clean.

**plan.md** is written and the build matches it. **notes.md:** nothing added.

- DECISION: [default] When does core drop `FACTORY_KEYS["gate_jobs"]`? Going ahead with: it stays past 1.16.0 until a later release removes it by hand, unless told otherwise.
  - OPTION: keep until a later release removes it by hand — hosts on 1.16.0+ still get a `breaking` entry; it isn't tracked in deprecations.toml
  - OPTION: add a deprecations.toml shim entry with a `remove_in` (e.g. 1.18.0) — release enforces its removal; one more shim to carry
  - WHY: the spec's *Contracts touched* leaves which release drops the note to the person, and this entry is a note about a retired key, not a shim

- UNTESTABLE: none
- PERSON: run `/sdlc:setup` in a scratch host whose `main` has `gate_jobs = 3` in `.sdlc/factory.toml`, and confirm the Step 4 dialog shows the one-line diff and that after yes only that line is gone (the spec's Verification), the maintainer

## Evidence

$ uv run --group dev pytest -q tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py tests/test_defaults.py -n 2
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_hand_gate.py -n 2
$ uv run --group dev pytest -q tests/test_round_tests.py tests/test_setup_lifecycle.py -n 2
$ uv run --group dev ruff check tests/test_setup_lifecycle.py && uv run --group dev ruff format --check tests/test_setup_lifecycle.py
