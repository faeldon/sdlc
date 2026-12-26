I built the change, and the full check passes, run remotely. One thing needs your call: outside the change folders, the landing's leak scan looks only for the terms in your private terms file. It does not use the other leak patterns (home-directory paths, bare change numbers), although the intent's Outcome asks for them. I filed that as a `[default]` decision below.

## What I built (Tier 1, one slice; `plan.md` written)

- **`train.py`:**
  - `leak_scan(root, folder)` returns two lists: lines found in the change folders, as before, and lines found in other pushed files.
  - The new `pushed_leaks(root)` lists the tracked files the checkout adds or changes since it branched from the base branch, outside every change folder. In a train that includes every change stacked below. It reports each line holding a term from `.sdlc/terms.local` in the main checkout as `<path>:<line>`, never the text. It skips untracked files, deleted files and files that aren't UTF-8 text, and reads nothing when there are no terms.
  - `leak_lines()` returns both lists together, so a hit in either still blocks reusing an earlier gate result.
- **`factory.py`:** the landing gate calls `leak_scan()`. `_leak_output()` now gives each kind of hit its own fix: `factory.py defuse` for lines in a change folder, and "the change's builder takes the term out, in a patch round" for code or docs, with no `defuse` offered.
- **Plan change:** I had planned a `term_lines()` helper in `factory.py`. Only `train.py` called it, and `tests/test_modules.py` requires such a function to live in that module, so it went into `pushed_leaks()`. `plan.md` says so.
- **Test files I changed to match:** `test_factory_gate.py` now stubs out `leak_scan`. `test_train_lifecycle.py` moves its list entry for functions that read the train's state from `train.leak_lines` to `train.leak_scan`. `test_modules.py` adds `leak_scan` to its list of train functions.
- **Docs:** `docs/REFERENCE.md`, `plugins/factory/README.md` and the land skill now describe the wider scan. My first edit put the land skill 103 bytes over its size limit (33,000 bytes, checked by a test); I shortened it, and it is now 32,999 bytes.

## Test added

`tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate`, run once with the term and once without:
- A scratch terms file in the main checkout, and a `land_remote` command that would pass.
- **With the term in `docs/guide.md`:** the gate fails without running anything (`Exit: leak`) and names `docs/guide.md:2`. The record says the term is in the change's code or docs, offers no `defuse`, and quotes the term nowhere. The change is put out of the train.
- **Without it:** the change lands through the remote gate.

## Proving the test can fail

- **Scan:** I flipped `if not base` to `if base` in `pushed_leaks()`. The `[term]` run failed on `assert [] == ['001-aa']`, because the change was never put out of the train. I put the line back and the test passed again.
- **Wording:** I passed `in_folders + pushed` as one list to `_leak_output()`. The `[term]` run failed on the assertion that checks for "the change's code or docs" and no `defuse`. I put it back and the test passed again.

## Named runs

- `tests/test_train.py -k "test_a_term_in_a_pushed_file or leak"`: 6 passed.
- `test_modules.py`, `test_factory_gate.py`, `test_train_lifecycle.py`, `test_windows.py` and `test_evidence_record.py`: 965 passed.
- Full `check`: green.

Nothing is left in `notes.md`.

- UNTESTABLE: none
- DECISION: [default: spec] Outside the change folders, should the landing scan look only for the main checkout's `.sdlc/terms.local` terms, not the leak patterns (the `DEFUSE` shapes)? The Outcome asks for both, and the open question recommends the change-number pattern everywhere. Going ahead with terms only unless told otherwise.
  - OPTION: terms only — this closes the bug's gap, because the terms are what a remote runner never sees. The repo's own scan already applies the patterns there. It leaves `tests/test_nothing_local.py` alone; that file plants home paths on purpose. It also adds no new rule for a host's code: a README saying `~/<dir>/` stays fine.
  - OPTION: patterns and terms, as the Outcome says — every landing that edits `tests/test_nothing_local.py` would fail, and a host's own legitimate home-path text in any file a change touches would block its landing. It would need a skip list or a config key, which is new scope.
  - WHY: the bug is the terms file missing on the runner, and the patterns already run there. Switching back is a one-line change in `pushed_leaks()`.

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py -k "test_a_term_in_a_pushed_file or leak"
$ uv run --group dev pytest -q tests/test_skills.py -k budgets
$ uv run --group dev ruff format --check .
$ uv run --group dev ruff check .
$ git grep -n "leak scan" -- docs README.md plugins/factory/README.md plugins/factory/skills
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594
```
