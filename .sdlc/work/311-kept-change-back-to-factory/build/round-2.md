D2 is built: a kept change whose first landing approved itself now lands after the person's fix, and its commit records `Sdlc-Landed: by=person`. The tests this round touches pass: 900 in the landing, skills, modules and autopilot files, and 22 in the train's kept, fix and close tests. ruff is clean on the edited files. I didn't run the full suite; the factory's gate runs it next.

**What changed (D2):**
- **`train --begin`** now records, for each change, whether its branch was already a landing commit when the train began (`relanded`). That is the case for a change an earlier train committed and then ejected.
- **`_relanded_by_person()`** (new) runs first in `land --close`. When the train was begun by person and the change is `relanded`, it rewrites the commit's `Sdlc-Landed: by=auto` (or `autopilot`) to `by=person`. The line's other keys and the rest of the message stay as they were, and the message goes in on stdin. A rerun finds nothing left to rewrite.
- **181 R9 still holds:** a change landed by auto inside the person's own train was not committed when that train began, so close still refuses its fix. `test_a_fix_already_made_is_still_a_signal` passes unchanged.
- **The R7 test** now begins its first train by auto, the realistic case. It asserts the change lands with `by=person` and no `by=auto` left. Before the code it failed with "landed by=auto, and a fix was made while landing: the gate is the person's"; after, it passes.

**Round 1 reviews:** every verdict was PASS and there is no `verified.md`, so no kept changes to address. I acted on three docs nits in `plugins/factory/README.md`:
- The `Fixed while landing` line now sits with the general fix text, since every landing fix that changes something gets it.
- The risk-signal list now includes changes the last landing review kept.
- The kept-change paragraph now says the landing is recorded as the person's.

**`plan.md`** describes `_relanded_by_person()` and the R7 test's first train by auto.

**`notes.md`** now holds two reviewer nits; the D1 lines are gone:
- If `_say_fixed()` fails after the amend, a rerun takes the already-made path and the paragraph is never added.
- R6's second-conflict case checks a source line rather than driving the stop.

I didn't act on the other test nits (other reviewer roles, `land-10` sorting).

D3 (the code reviewer's default) I left alone: the code follows R2 as written.

- BUILT: D2: `land --close` records a change relanded by a train the person began as `Sdlc-Landed: by=person` (`_relanded_by_person()`, `relanded` recorded at `train --begin`), so its fix lands
- DECISION: [default] (supersedes D1) Record a relanded change as `Sdlc-Landed: by=person` when the person's train closes it, as D2 decided, rather than leaving close's refusal. Going ahead unless told otherwise.
  - OPTION: build D2's answer — the change lands after its fix, and the record says who passed it
  - OPTION: leave close as D1 assumed — contradicts D2, the person's answer
  - WHY: D2 is the person's decision; D1 no longer describes the code
- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_skills.py tests/test_modules.py tests/test_autopilot.py
$ uv run --group dev pytest -q -n 4 tests/test_train.py -k "kept or fix or reviewed_afresh or unreadable or close"
