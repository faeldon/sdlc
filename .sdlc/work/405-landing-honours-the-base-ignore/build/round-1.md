A landing no longer refuses or stages an untracked file that the base branch ignores. The file stays in the worktree, and a file the base doesn't ignore is refused exactly as before. The change is built and uncommitted. In my session's full run, 4 of 6,318 tests failed: I fixed the two that were mine, and the other two came from this session's own settings. I didn't rerun the full suite after that fix.

**What changed** (one slice, test first):
- **How the base's rules are read:** a new function, `_base_ignored()`, takes every `.gitignore` from the base branch's committed tree, nested ones included. On your open question, nested ones count, because git applies them. Each file is written as the base holds it into a temporary folder, and `git check-ignore --no-index` judges the paths against that folder. The change's own ignore files are never read, so a change can't widen its exemption. If anything fails to read, nothing is exempt and the checks refuse as they do today. Nothing is deleted.
- **`commit`:** `_ship_args()` passes `--leave=<path>` to core `ship` for each such file. Without it, core `ship` refuses any untracked file the landing doesn't name.
- **`stack` and the record's amend:** `_amend_record()` leaves these files out before it looks for strays. A tracked file under an ignored path still counts as an edit. `_dirty()` had no other caller and is gone.
- **Fix at landing:** `land-fix` neither lists these files nor counts them as strays.
- **Two support edits in `factory.py`:** my first version emptied each step's cache of git reads, which pushed a three-change train past its limit of 156 git calls (157). I now reach git only through the landing's own runner and class `ls-tree` and `check-ignore` as reads. The two pinned tables of git environment overrides in `tests/test_modules.py` also gained the new call.
- **Land skill:** `skills/land/SKILL.md` now says such a file is left in the worktree.

**Test added:** `test_a_landing_leaves_out_what_the_base_ignores` in `tests/test_land.py`. The base adds `gen/` to its `.gitignore` after the change branched, and an untracked `gen/out/big.bin` sits in the change's worktree.
- `land` refuses `tool.lock` but doesn't name `gen/`. With `tool.lock` removed it commits, `gen/` isn't committed, and the file is still there.
- The train's `stack` refuses `keep.bin`, and refuses an edited tracked `gen/kept.txt`. With both cleared, the stack goes through and the file is still there.
- I saw it fail first for the expected reason: the refusal named `gen/out/big.bin`.

**Test runs:**
- The new test passes.
- `tests/test_land.py`: 267 passed.
- `tests/test_modules.py`: 144 passed, after updating the override tables.
- The git-reads, Windows, modules and skills files together: 939 passed.
- The two git-runner and git-call-limit tests from `tests/test_train.py` pass with the git-reads and Windows files (277 passed). My first full run of `tests/test_train.py` had one failure, which led to the runner change above. I haven't rerun the whole file since.
- ruff is clean.
- In the full suite, `test_a_sessions_bash_timeouts_make_room_for_the_wait` (2 cases) failed only because this session sets its own Bash timeouts. With those two variables unset it passes (3 passed).

**Plan and notes:** `plan.md` records the switch from a scratch git repo with its own runner, which broke the two invariants above, to the current approach. `notes.md` has one open follow-up, below.

- FINDING: The "changed since its last review" signal (`land_unreviewed()`, through `_tree_hashes()`) still counts an untracked file the base ignores. Gate output written before the commit therefore takes an `auto` landing away, and a change landed again after an ejection, still carrying that output, goes to the person. This change's intent covers only the untracked and dirty checks, so the new test lands as the person; it's in `notes.md`.
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_land.py -q -n "${SDLC_CPUS:-2}" --dist worksteal
$ uv run --group dev pytest tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores tests/test_train.py::test_landing_starts_git_only_through_its_runner tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound tests/test_git_reads.py tests/test_windows.py -q -n "${SDLC_CPUS:-2}" --dist worksteal
$ uv run --group dev pytest tests/test_windows.py tests/test_modules.py tests/test_skills.py tests/test_git_reads.py -q -n "${SDLC_CPUS:-2}" --dist worksteal
$ uv run --group dev pytest tests/test_modules.py -q -n "${SDLC_CPUS:-2}" --dist worksteal
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait -q -p no:randomly
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
