Build done. The plain readings of the train of three now start **242 git processes, down from 329**, and all 6316 other suite tests pass. The full gate run (`factory.py check 407`) still failed on two tests in `test_machine.py` that read my session's environment; details at the end.

**The before count was 329, not 352.** That's because 385 and 388 landed after 310 measured 352. The R3 ceiling of 316 is still met easily.

**What changed.** I profiled the base code first with a throwaway harness, which I've since deleted. `notes.md` has a row per reading and says how the profile was taken. Each of the three cuts combines calls into one git process, and each answer is read as before:

| Cut | Where | What it does | Saved |
|---|---|---|---|
| A | `_landing_commit()` in `landing.py` | the tip's message and its intent come from one `git show`; the `rev-parse` stays, because step 2 reuses it | 24 |
| B | `_change_checkouts()` in `landing.py` | each checkout's branch comes from the `worktree list` the reading already asked; `current_branch()` is only called for a detached checkout. A checkout whose folder is gone is skipped, as before. `sdlc.py`'s `_change_trees()` already does this (385 R8) | 42 |
| C | `_rebasing()` in `factory.py` | both `--git-path`s in one `rev-parse` | 21 |

The memo's rules are untouched: nothing new is kept, no state key is added, and no read moves past a boundary. The profile showed nothing worth cutting with the spec's other two kinds of cut, and `notes.md` says why.

**Bounds in `tests/test_train.py`:**
- `READING_GIT_BOUND`: 370 → 255 (242 plus 5%).
- `TRAIN_GIT_BOUND`: 559 → 515 (468 plus 10%; it was 512 on the base code).
- `STEP_GIT_BOUND`: stays 156. The steps count 142 both before and after, and the comment says so.
- The only lines removed from the file are two constants and one comment line. `STEP_GIT_BOUND` is unchanged and only gained a comment line.

**R8.** New test `test_a_carried_fix_already_made_is_done_with`. To check it can fail, I removed the already-made `unlink` for one run: the test went red because `runs/land-fix-carried` was in the change's own commit. I then put the line back.

**Test durations** (serial, M1 Max, machine under load): `test_train.py` took 600.18s before and 555.28s after. Trust the direction more than the size.

**Tests run:**
- `test_git_reads.py`, `test_train.py` and `test_autopilot.py`: 420 passed, 1 skipped.
- The spec's `-k "git or memo or carried_fix_already_made"` run: 31 passed.
- Before any cut, I saw the reading-bound test fail with the bound at 316.
- All five `checks.md` sections exit 0.
- Ruff check and format are clean.

**The full gate failure.** The two failures are `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0]` and `[host2]`. The factory gives my session `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`, and the test never clears them before setting its own. With both unset it passes, 3 of 3. This change touches nothing on that path, so I left it as an unticked follow-up in `notes.md`. The script's gate will show whether its environment has the same leak.

**`checks.md`.** Its git blocks write `${base}:path`, not `$base:path`. In zsh, which this session's tool runs, `$base:t` is read as a modifier, and the first run failed that way.

**`plan.md`.** Written before the code, and the build follows it.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_git_reads.py tests/test_train.py tests/test_autopilot.py -q -n "${SDLC_CPUS:-4}" --dist worksteal
$ uv run --group dev pytest tests/test_train.py -q -n "${SDLC_CPUS:-4}" --dist worksteal -k "git or memo or carried_fix_already_made"
$ f=.sdlc/work/407-train-reading-asks-git-less/notes.md && grep -qx '## Reading profile (before)' "$f" && test "$(awk '/^## /{on = ($0 == "## Reading profile (before)")} on && /^\| [0-9]+ \|/' "$f" | wc -l | tr -d ' ')" -eq 12
$ f=.sdlc/work/407-train-reading-asks-git-less/notes.md && grep -qx '## Cuts' "$f" && grep -qx '## Reading profile (after)' "$f" && awk '/^## /{on = ($0 == "## Cuts")} on && /^Rows: /' "$f" | grep -q .
$ base=$(git merge-base HEAD main) && allowed=$(git show "${base}:tests/test_train.py" | grep -B6 -E '^(READING|TRAIN|STEP)_GIT_BOUND = ' | grep -E '^(# |(READING|TRAIN|STEP)_GIT_BOUND = )') && removed=$(git diff -U0 "$base" -- tests/test_train.py | grep '^-' | grep -v '^---' | cut -c2-) && test -z "$(printf '%s\n' "$removed" | grep -v '^$' | grep -vxF "$allowed")"
$ base=$(git merge-base HEAD main) && ! git diff -U0 "$base" -- plugins/factory/scripts/ | grep -E '^\+[A-Za-z_][A-Za-z0-9_]* *(: [^=]+)?= ' && keys=$(git diff -U0 "$base" -- plugins/factory/scripts/ | grep '^+' | grep -v '^+++' | grep -oE '(state|mine)\["[a-z_]+"\]|mine\.update\([a-z_]+=' || true) && for k in $keys; do git show "${base}:plugins/factory/scripts/landing.py" "${base}:plugins/factory/scripts/factory.py" | grep -qF "$k" || exit 1; done
$ f=.sdlc/work/407-train-reading-asks-git-less/notes.md && grep -qx '## Test durations' "$f" && test "$(grep -cE '[0-9]+\.[0-9]+s summed' "$f")" -ge 2
