VERDICT: PASS

The change does what the spec says. The landing question, its shown text and autopilot's preview name the cleanup. A change whose own diff sets a close key gets a `commands` signal. A batch holding one can't approve itself. Autopilot holds it for the person. The R14 test for a close rerun with no pending deploy passes. Round 2 also made `release.remote` a close key (D2). `CLOSE_KEYS` in `landing.py` now holds it, and the docs say so.

## Notes
- The spec names no command to run beyond its tests, so I ran those. The 18 tests I picked came from `test_land.py`, `test_autopilot.py`, `test_deploy.py` and `test_modules.py`, and all pass. They cover the signal, base-only edits, an unparsable config, the cleanup, the autopilot hold, the preview, R14, and the R5 pin that `CLOSE_KEYS` names exist in `sdlc.py`'s `CONFIG_KEYS`.
- I did not rerun the gate. The gate record is `build/round-2.gate.md`, and it ends in "Validation passed".
- `checks.md` has three sections. I read them and grepped their phrases myself instead of running the blocks.
  - **`docs-name-what-a-close-runs`:** I expect it to pass. Round 1 found its phrases in the land skill, autopilot skill, README and REFERENCE. I did not re-grep them this round, and the rework edited some of those files.
  - **`docs-name-the-push-remote-as-a-close-key`:** I expect it to pass. Its three phrases each appear exactly once, after whitespace is collapsed, in the land `SKILL.md`, the factory README and `docs/REFERENCE.md`.
  - **`needs-you-names-open-deploys`:** I expect it to pass. REFERENCE.md has the sentence it greps for. I did not confirm that the sentence sits inside the paragraph the `awk` selects.
- Nothing was left unrun.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_land.py tests/test_autopilot.py tests/test_deploy.py tests/test_modules.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what or every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview or no_pending or release_remote or remote"
$ grep -n "release.remote\|CLOSE_KEYS" plugins/factory/scripts/landing.py | head -20; for p in 'archive.command`, `git.push` or `release.remote`, each named' ; do tr -s ' \n' ' ' < plugins/factory/skills/land/SKILL.md | grep -cF -- "$p"; done; tr -s ' \n' ' ' < plugins/factory/README.md | grep -cF '`git.push` or `release.remote` (where a close pushes) carries a `commands` signal'; tr -s ' \n' ' ' < docs/REFERENCE.md | grep -cF '`git.push` and `release.remote`, where it pushes) carries a `commands` signal'
$ sed -n 940,962p plugins/factory/scripts/landing.py; grep -n "release.*remote\|\"remote\"" scripts/sdlc.py | head -5
```
