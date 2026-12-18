I've built round 2. The person's answer to D2 is in: `release.remote` now counts as a close key. All the change's named tests pass, and so do its three acceptance checks.

**What changed**
- **Code:** `CLOSE_KEYS` in `plugins/factory/scripts/landing.py` gains `("release", "remote")`, last, after `git.push`. Close pushes to `release.remote`, which it reads from the main checkout as it starts, the same way it reads `git.push`. So a change that moves it now gets a `commands` signal, is listed under `What a close runs, as it sets it:`, and adds the question's clause. Such a batch never approves itself, and autopilot holds the change for the person. Nothing else needed changing.
- **Docs:** the land skill's signal list, the factory README's landing paragraph and REFERENCE.md's `close_cleanup_runs` paragraph now list `release.remote` beside `git.push`. I rewrapped those lines.
- **`plan.md`:** a new work-order step 6 for D2, and two entries added to its Tests list.

**Tests**
- `tests/test_modules.py::test_close_keys_are_config_keys` now expects seven keys with `("release", "remote")` last. It was red first (6 ≠ 7).
- New: `tests/test_land.py::test_a_change_that_moves_the_push_remote_carries_a_signal`. A change sets `git.push = ["close"]` and `release.remote = "upstream"`. The test checks that the entry's only signal kind is `commands`, `clear` is false, the entry's `commands` lists both keys in order, and the shown text has `  - release.remote: unset → "upstream"`. It was red first, then green after the one-line fix.
- New `checks.md` section `docs-name-the-push-remote-as-a-close-key`: it fails if any of the three docs stops naming `release.remote` as a close key.

**What I ran**
- 11 landing tests for this change: all pass.
- 6 autopilot and modules tests: all pass.
- `tests/test_skills.py`, `tests/test_feature_map.py` and `tests/test_nothing_local.py`, since a skill and docs changed: 593 pass.
- ruff check and format check on the three Python files: clean.
- All three `checks.md` sections, through a small runner script: each exits 0.

`notes.md` has nothing new. I didn't escape the U+202E and U+2028 characters in `_close_value()`, which the security reviewer raised. The approver filed it as a nit, not a requested change.

- BUILT: D2: `release.remote` is a close key, last in `CLOSE_KEYS` after `git.push`, so a change that moves it carries a `commands` signal and is named in the landing's question and shown text; the README, the land skill and REFERENCE.md list it.
- FINDING: `spec.md` still says "The six keys below are called the close keys" and lists six, and R12's README key list follows it. Since D2 the code and docs have seven. `spec.md` isn't mine to edit, so D2 is the only record of the seventh key until someone updates the spec.

No new decisions raised this round.

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py::test_a_change_that_moves_the_push_remote_carries_a_signal tests/test_modules.py::test_close_keys_are_config_keys
$ python3 /tmp/b452/run_checks.py .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets/checks.md
$ uv run --group dev pytest -q -n 4 tests/test_land.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what or push_remote or landing_question"
$ uv run --group dev pytest -q tests/test_autopilot.py -k "every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview" tests/test_modules.py -k "close_keys or every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview"
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py
$ uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py
```
