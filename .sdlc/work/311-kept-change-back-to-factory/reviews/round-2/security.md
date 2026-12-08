VERDICT: PASS

- PREEXISTING: plugins/factory/scripts/landing.py:1645: the only check on `--by person` for `train --begin` is that the skill passes it after the person's yes. `factory.by_refusal()` stops a process from falsely claiming to be autopilot, but nothing stops one from falsely claiming to be the person. Any same-user process can begin a `by=person` train. That already means it can write `Sdlc-Landed: by=person` on a new landing. This change also lets that train rewrite an earlier commit's `by=auto` (D2). This is the trust model the repo already states, so it is filed for later and not reworked here.

## Notes

This round changed three places. `_relanded_by_person()` and the `relanded` flag on a train's entry put D2 into effect. `land_reviews()` was pulled out of `land_verdict()` and is shared with `kept_at_landing()`. The README now describes both, and `tests/test_train.py` has a new end-to-end test. I found nothing Critical or High.

**Trust boundaries checked (STRIDE)**
- **Who approved the landing** (`_relanded_by_person()`): this is the part of the rework that matters for security, because it turns a self-approved record into the person's. It only does so when all of these hold:
  - the live train's `by` is `person`;
  - the change's train entry has `relanded`, which `_train_begin` sets from `_landing_commit()`: the branch tip carries `Sdlc-Landed:` and the intent is `shipped`;
  - the commit says `by=auto` or `by=autopilot`.

  An autopilot train is `by=autopilot`, and a clear batch is `by=auto`, so neither can reach the rewrite. Autopilot can't begin a `by=person` train, because `by_refusal`/`BY_VALUES` and `_stored_fixes` refuse it. In a person's train, the change was in the batch the person approved, with its `fixed`/`resolved`/`kept` signals shown. So the new record is accurate, and the 181 R9 check that follows (`landed by=auto … the gate is the person's`) loses nothing it was protecting. The rewrite only changes the `by=` value. The regex is anchored to the start of a line and leaves `impact=`/`proposed=` and every other line as they were. The message goes in on stdin with no shell. It amends `root` (the change's worktree, the same tree `_amend_record()` amends), and it runs before `named is None` is checked, which is harmless because without a train it returns None. If the amend fails, the close stops through `_close_stopped`. It never pushes.
- **Model output in the offer** (`kept_at_landing()` now uses `land_reviews()`): the lines are still whitespace-collapsed before they go into `shown` and `offer`. The refactor reads verdicts exactly as the inlined code did, by `opening()` with `VERDICT_RE` and `CHANGE_RE`, so how `land_verdict` reads verdicts hasn't changed.
- **Records not vouched for** (`reviews/land-*`, `verified.md`): unchanged since round 1 and still Info. A forged line can only add the `kept` signal or move a change into the excluded list, so it makes landing stricter, never looser.

**Low**
- `_relanded_by_person()` and `_say_fixed()` each call `subprocess.run` for the same `git commit --amend --cleanup=whitespace -F -` and repeat the same 5 lines. Unlike `factory._git`, they don't catch `FileNotFoundError`. That can't happen in practice, since git has just run.
- NIT: plugins/factory/scripts/landing.py:2263: `_relanded_by_person()` and `_say_fixed()` duplicate the stdin amend call. A shared `_amend_message(root, text)` would put the error handling in one place {refactor S low}

**Done well:** the rewrite happens only in a person's train and only for a change an earlier train had already committed. It runs before the existing `by=auto` check, so that check still applies to every other case. The new test checks that the closed commit has no `by=auto` left on it.

**What I checked and ran**
- I read `intent.md`, `decisions.md` (D1 superseded by D4; D2 decided; D3 open, not mine), my round-1 review, and the full `landing.py` diff. I also read the code around `cmd_land_close`, `_train_begin`, `_landing_commit`, `train_names` and `_close_stopped`, plus the README and `tests/test_train.py` diffs.
- The gate record `build/round-2.gate.md` shows PASS (`./check.sh`, exit 0).
- I ran `pytest tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing`: 1 passed.
