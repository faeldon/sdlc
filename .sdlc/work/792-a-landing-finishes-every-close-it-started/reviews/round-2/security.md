VERDICT: PASS

## Notes

I found no Critical or High issues in round 2. The rework adds one read-only git check, and that check prevents something rather than allowing it: a change whose `Close` commit is gone from the base branch is now never merged or closed a second time. Your direction R1 is followed in both places it names.

**Trust boundaries reviewed, using STRIDE**
- **The train's `landed` mark compared with the base branch (`close_gone()`, `landing.py`).**
  - The new check runs one `git log refs/heads/<base> --first-parent --grep=^Close <name>$`, the same reading as `sdlc.py`'s `close_on_trunk()`.
  - `base` comes from the train's state in the git common dir. Before it reaches git it gets a `refs/heads/` prefix, so it can't be read as an option.
  - `name` is a change folder's `NNN-slug`.
  - **Tampering and elevation of privilege:** someone could move the base branch back by hand past a landed `Close`. Before this rework, the finish would then merge and close the change again. Now the train's reading and `land --close` both refuse before `close --check` is even read.
  - **Fails closed:** if git can't read the base branch, `_git()` returns None and the check refuses with its own message.
  - The test `test_a_landed_change_whose_close_the_base_lost_is_refused_never_closed_again` checks three things: `sdlc.py close` never runs, the base branch stays where it was moved, and the train's record and the worktree are untouched.
- **The new stops after a push (`_landed_stop()`).** It is called from `_close_here()`, `_pr_waiting()` and `_direct_closed()`. These only change what the report says once close has failed; nothing new is written or pushed. `way_on` sends the person to a rerun or to `/sdlc:close`, and each of those asks its own question.
- **`train --stop`'s `left_unfinished`.** It only reads. A change whose `Close` is gone gets the way back (put the `Close` back first), never `/sdlc:close` alone.
- **`trackers/github.py` (`_labels_held()`).** Both sides of the comparison are now limited to `_managed()`, which settles round 1's correctness note. The worst outcome is still one extra `issue edit`, which writes the record back. Nothing leaks and no access is granted.
- **Skill side files (`resume.md`, `steps.md`) and the README.** These are prose only: no new bash command, no new `allowed-tools` rule and no new push.

**Low / Info**
- `close_gone()` builds its `--grep` regex from the change name without escaping it, as `close_on_trunk()` does. Change names are `NNN-slug`, so there is nothing to exploit. Not a finding.
- `close_gone()` is a copy of `close_on_trunk()`, because `factory.py` never imports `sdlc.py`. Nothing pins the two to each other. That is a correctness concern, not a security one, so I leave it to that pass.

**Kept change from last round (test pass):** done. `@needs_uv` now sits right above `test_a_landed_change_with_its_worktree_standing_is_finished_first`'s `parametrize`. The helper `_landed_unfinished` carries no decorator. The new tests that run `uv` carry it too.

**Done well:** the check is made before close is read, in both the reading and `land --close`. So a base branch moved back can't reach any of close's merge steps. When git can't read the base branch, it refuses rather than guessing.

**What I checked and ran**
- **Read:** the intent, the spec, `decisions.md` (D1, D2 and direction R1), and my own round-1 review.
- **Gate:** `build/round-2.gate.md` says `GATE: PASS`, round scope.
- **Diff:** I read the diff of `landing.py`, `train.py`, `trackers/github.py`, the land skill's side files and the README.
- **Compared:** `close_gone()` against `close_on_trunk()`, and `factory._git()`'s return of None.
- **Tests:**
  - `pytest tests/test_train.py -k "landed or unfinished or moved or finish"`: 15 passed.
  - `pytest tests/test_archive.py`: 250 passed.
