---
id: 288
slug: host-found-config-publish-retro
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 288 — Three faults found in hosts: retro's host version, a push-only publish, and docs.reviewed · plan

> Written by the builder after reading the code the Approach names.

## Files to change

- `scripts/sdlc.py`: `DOC_LISTS` gains `"reviewed"`, so `_apply_config()` takes a list of paths
  for it (and `LIST_KEYS` with it), and `cmd_config()` gives `docs.reviewed` back as written
  (folders and globs, so no `exists` check). `cmd_publish()`: with no `release.version_files`, a
  push-only plan, the one step `push <base>` (the same `closing._push()` through the same step
  list, never forced), after the same `_release_refusals()` and the remote check; the version,
  tag and command steps are skipped. With version files the path is unchanged, the "no tag"
  refusal included.
- `scripts/retro.py`: `hosts_figures()`'s `versions` becomes `{"setup_recorded": {...}}`, the
  counts by the version each host's `setup.json` last recorded; `behind` and its comparison go.
  No drift figure: `drift()` for a host would read the host's checkout through the running
  plugin's defaults, more than the git reads `hosts` is bound to, so the block says nothing
  about setup. `_hosts_text()` renders the table as "Setup last recorded at" with a sentence
  saying it is not the version the host runs.
- `skills/retro/SKILL.md`: `versions` described as `setup_recorded`, never a version run.
- `skills/publish/SKILL.md`: the description and Step 0 say a repo with no version files
  publishes the push of the base branch alone.
- `docs/REFERENCE.md`: *Releases* (a repo with no `version_files` publishes the push alone) and
  the retrospective's `hosts` paragraph if it names versions.
- `tests/test_retro_hosts.py`, `tests/test_push.py` (publish: it holds the bare-remote helpers),
  `tests/test_config_resolution.py`.

## Work order

1. `docs.reviewed` as a list: test that `reviewed = ["docs/", "README.md"]` gives no warning and
   `load_config` returns it; add `"reviewed"` to `DOC_LISTS`.
2. Push-only publish: tests that `publish --check` with no version files and the base ahead of
   the remote gives `will_run == ["push main"]` and no refusal, that `publish` pushes it and the
   remote then holds it, and that with version files and no tag it still refuses; then the
   branch in `cmd_publish()`. Then the skill and REFERENCE.md.
3. Retro's host versions: update the hosts test to read `versions["setup_recorded"]` and assert
   no `behind`, and the rendered text names what it is; then `hosts_figures()` and
   `_hosts_text()`, the skill and REFERENCE.md.

## Tests

- Outcome "docs.reviewed": `test_config_resolution.py::test_docs_reviewed_is_a_list_of_paths`.
- Outcome "publish": `test_push.py::test_publish_without_version_files_pushes_the_base_alone`
  and `test_publish_with_version_files_still_refuses_without_a_tag`.
- Outcome "retro": `test_retro_hosts.py::test_two_fixture_hosts_give_known_counts` (`versions`
  is `setup_recorded` alone, no `behind`) and `::test_the_report_has_a_hosts_section` (the note
  `SETUP_RECORDED_NOTE`, no "behind").

## Rollback

`git revert` covers all of it: nothing is written outside the repo by the change itself. A
push-only publish a host ran in the meantime has put its base branch on its remote, which no revert
takes back, and needn't: it is the push the host would have made by hand.
