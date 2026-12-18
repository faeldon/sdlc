I made both kept fixes. Both were doc edits only, with no code or test changes. The tests that read `AGENTS.md` and `docs/REFERENCE.md` pass (1324), and so does the `checks.md` acceptance check. I didn't run the full suite this round.

- KEPT C1 (`docs/REFERENCE.md`): "It holds the plugin version…" now follows "committed with the rest." again, so "It" refers to the record. The `setup-commit` sentences now have a paragraph of their own, **`sdlc.py setup-commit`**, right after the `.sdlc/setup.json` one. It says what the command commits, that it never pushes, when it refuses, and that `--check` writes nothing and gives what the question shows.
- KEPT C2 (`AGENTS.md`, the *Setup: `drift()` and `readiness`* paragraph): it now gives the command's rules:
  - one commit on the base branch in the main checkout, made under `_main_lock()`;
  - only the named paths that changed plus `.sdlc/setup.json`, staged by literal pathspec;
  - only paths `setup_writable()` allows, and never one under `work_rel()`;
  - the subject from `SETUP_SUBJECTS`, with no trailer;
  - every refusal found before anything is staged, and a commit git refuses is unstaged again;
  - it never pushes and is not in `READ_ONLY`;
  - `--check` writes nothing, so it isn't a write before a WAIT.

`plan.md` now lists `AGENTS.md` and the new REFERENCE paragraph under *Files to change*. Nothing new went in `notes.md`.

No new decisions. The round-1 default (`setup_writable()` also accepts the config's `HOST_DOCS` paths) still stands.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_archive.py tests/test_config_resolution.py tests/test_defaults.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_modules.py tests/test_nothing_local.py tests/test_readiness.py tests/test_release.py tests/test_surface.py tests/test_update.py tests/test_skills.py
$ sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/436-setup-commits-what-it-wrote/checks.md)"
```
