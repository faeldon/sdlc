I added tests that pin all three behaviours 605 left untested. Production code is unchanged, the new assertions pass, and I watched each one fail when I broke the code it covers. I reran the two commands you flagged on their own, without pipes, and both passed. Nothing has been edited since the full gate ran green.

**What changed**
- **PowerShell edits (`tests/test_metrics.py`):** `test_a_shell_edit_is_known_by_its_command` now also calls `metrics._shell()` as `PowerShell` on every row whose first word is a `PS_WRITES` cmdlet. That covers `Set-Content` (both cases), `Add-Content`, `New-Item` as a file, and the two `New-Item` directory rows that should not count as writes. The `'x' | Out-File …` row doesn't start with a cmdlet, so it stays a `Bash` case only.
- **Memo exemption (`tests/in_process.py`):** `EXEMPT` is keyed by name, so I couldn't give `sdlc.py` its own entry. I reworded the single `_GIT_MEMO` entry to name both memos and say why each is safe. `factory.py`'s: a step starts with none and the parent's is left emptied. `sdlc.py`'s: it is none outside `git_memo()`, which only `retro.py` opens and which sets it back to none on the way out. Since this is wording only a revert could break, it is pinned by a `checks.md` acceptance check rather than a suite test.
- **Deploy lock (`tests/test_deploy.py`):** the new `test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped` holds the change's deploy lock through a close. It asserts the report and the record both say `stopped`, no exit, its command, and "its lock couldn't be taken", and that nothing ran. The existing `_held()` helper reached the path, so `closing.py` needed no seam.

**Proof each test can fail** (code put back with Edit each time and rerun green):
- **PowerShell edits:** I changed `PS_WRITES` in `scripts/metrics.py` to apply only to `Bash`. Five cmdlet rows went red on `assert False is True`.
- **Memo exemption:** covered by the `checks.md` section "The memo exemption names both scripts", so it needed no broken run. `sdlc.py accept 609` passed it.
- **Deploy lock:**
  - I changed the why in `_note_deploying()` to "its lock was free". The test went red on the `why` field.
  - I skipped the lock check (`if False and not _hold_deploy(c)`). The test went red: the report said "its deploy is running in another close".

**Plan and notes:** `plan.md` is written and the build follows it. Nothing is left in `notes.md`. No counts or lists changed, so no docs needed updating.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff changes only test files and one exemption's wording, so no behaviour changes for a review to check

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_deploy.py::test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command
$ uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named
$ uv run --group dev ruff format --check tests/in_process.py tests/test_deploy.py tests/test_metrics.py scripts/closing.py scripts/metrics.py
$ uv run --quiet --script scripts/sdlc.py accept 609
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 609
```
