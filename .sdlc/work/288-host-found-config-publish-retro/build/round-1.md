All three faults are fixed and the full gate passes: 4728 passed, 30 skipped, ruff clean, plugin validate passed. Nothing is committed. Because this Tier 1 change touches several files, I wrote a `plan.md`.

**1. `docs.reviewed` as a list.** `DOC_LISTS` in `scripts/sdlc.py` now includes `"reviewed"`, so the list no longer gets the "must be a string" warning and is read in as written. `config` didn't return `docs.reviewed` at all before, so `cmd_config()` now gives it back unchanged. Its entries are folders and globs, so it isn't checked for missing files.
- Test: `tests/test_config_resolution.py::test_docs_reviewed_is_a_list_of_paths`. It failed first on the "must be a string" warning, then on the missing key, and passes now.

**2. Publish in a repo with no version files.** `cmd_publish()` no longer refuses when `release.version_files` is unset. The version, tag and publish-command steps are skipped, and the one step left, `push <base>`, uses the same `closing._push()` call and is never forced. The existing refusals (wrong checkout, wrong branch, uncommitted changes, no remote) still apply. A repo that does version files behaves exactly as before, including the "no tag" refusal.
- `skills/publish/SKILL.md` (description and Step 0) and REFERENCE.md *Releases* now say this.
- I put the tests in `tests/test_push.py` rather than `tests/test_release.py`, because that file already has the bare-remote helpers.
  - `test_publish_without_version_files_pushes_the_base_alone`: `--check` shows an empty `will_run`, then `["push main"]` with two closed changes ahead, then publish pushes it. It failed first on the old refusal.
  - `test_publish_with_version_files_still_refuses_without_a_tag`: a versioned repo with no tag is still refused and nothing is pushed. This refusal had no test before, so this one passed from the start.

**3. Retro's host versions.** In `scripts/retro.py`, `hosts.versions` is now `{"setup_recorded": {...}}`, and `behind` and its version comparison are gone. The report's table is headed "Setup last recorded at", with a note (`SETUP_RECORDED_NOTE`) saying this is not the version the host runs.
- The Approach offered a drift count instead. I left it out because working out a host's drift reads its checkout through this plugin's defaults, which is more than the git-only reads `hosts` is limited to.
- `skills/retro/SKILL.md` and REFERENCE.md's `hosts` paragraph are updated.
- Two tests in `tests/test_retro_hosts.py` changed: `test_two_fixture_hosts_give_known_counts` and `test_the_report_has_a_hosts_section`. Both failed first on the old shape.

**`plan.md`** now records the publish tests' move to `test_push.py`, the extra `cmd_config()` output and the exact test names. Nothing was added to `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_config_resolution.py tests/test_push.py tests/test_retro_hosts.py tests/test_release.py tests/test_skills.py
$ uv run --group dev ruff format scripts tests && uv run --group dev ruff check scripts tests && git status --short
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 288
