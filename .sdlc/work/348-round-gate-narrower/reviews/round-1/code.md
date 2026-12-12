VERDICT: CHANGES

- CHANGE: [correctness] .sdlc/round-tests.py:604: a change to `guide/review.md`, `guide/process.md` or `agents/reviewer.md` no longer selects `tests/test_feature_map.py`, though the old selector did and that test can fail on any of them. It reads them through `_prose_files(root)` (`root.glob(pattern)`), and the helper's `root` parameter counts as a scratch folder. This breaks the intent's "may only drop a test the diff cannot affect". Fix: resolve a module-level helper's parameter from the arguments its callers in the same module pass (`_prose(ROOT)` → `_prose_files(root)`), leaving `tmp_path` scratch. Failing that, add `tests/test_feature_map.py` to `ALWAYS`. Either way, add a test on this repo for the `guide/review.md` case.
- CHANGE: [correctness] .sdlc/round-tests.py:617: listings the selector can't fully read come out narrower, not wider. I checked each case against `skills/ship/SKILL.md` and `lists()` returned False. (1) In `(ROOT / "skills" / name).glob("*.md")` with `name` a parameter, the unknown part is dropped, so it lists `skills/*.md` only. (2) In `for d in (ROOT / "skills" / "ship", ROOT / "docs"): d.glob("*.md")`, `_folders()` returns None for a tuple, so it counts as scratch. (3) The same happens for `for d in (ROOT / "skills").iterdir(): d.glob("*.md")`. Fix: when a joined part can't be read, keep the base folder and match any depth under it. Make `_folders()` union the elements of a tuple, list or set. Treat a name bound from a checkout listing as any folder under the listed one. Add these three shapes to `LISTERS`.
- CHANGE: [correctness] .sdlc/round-tests.py:743: tests that read script source through a listing are dropped on a comment or docstring edit. `for p in (ROOT / "scripts").glob("*.py"): p.read_text()` gives `reads_doc() == False`, because a loop name over a glob reads as no path. A loose comment between definitions (line 878) never calls `reads_doc()` at all, so it runs no source reader. Tests such as `test_no_old_rules_remain` in `tests/test_evidence_record.py` scan every factory script's text, comments included, so such an edit can turn them red. Fix: count a file as a source reader when it reads files (`read_text`, `read_bytes`, `open`) and `lists()` holds the changed script's path. Run the source readers for loose-comment changes too. Add a scratch test for each case. This will raise the R12 count, so update `PROSE_CAP` and D1's figure to match.

## Notes

**Optional**
- R12's cap of 22 against the spec's 20 is already open as D1, so I haven't raised it again. D1 doesn't say that the 22 leaves out `tests/test_round_tests.py`. On this checkout the selector actually picks 23 files for a `cmd_verdicts` prose-only edit.

**Nits**
- NIT: tests/test_round_tests.py:915: `PROSE_CAP` is compared after removing this test file, so the pinned figure is one below what the selector really picks; say so in D1 or count it {tests S low}
- NIT: .sdlc/round-tests.py:627: `os.path.join(ROOT, "docs")` reads as a scratch folder, so `os.listdir` on it lists nothing; handle `os.path.join` like `joinpath` {robustness S low}

**Done well**
- The prose-only comparison is a small AST check that stays code whenever a definition is missing or duplicated on either side.
- Keeping the `#!` line and the PEP 723 block as module-level changes is a sensible widening, and it is tested.
- The bound-module rule reads the loaders instead of relying on a hand list, and its test pins the exact set for this repo.

**What I ran**
- I read the gate record: `./round-check.sh`, PASS. I didn't run the gate or any test.
- I used `git diff`, `git status`, `git show` and `grep`.
- I ran three throwaway probe scripts with `uv run --no-project --python 3.12 python -B`. They called `lists()`, `reads_doc()`, `select()` and `select_names()`, including the old selector from `HEAD`.
- I wrote those scripts to `/tmp`, outside the repo, and removed them afterwards. The worktree is unchanged.
