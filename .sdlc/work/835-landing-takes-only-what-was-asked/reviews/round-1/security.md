I found no Critical or High issues, so I'm returning PASS.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** Two inputs cross a boundary here:
- `LAND_SHOWN`, the landing question's record, kept in the git common dir. Only `land-check --asking` writes it, and that is refused in an agent's session and under autopilot.
- The idents a person passes to `train --begin`.

The change adds a control on top of these. `asked_refusal()` stops `--by person` from taking a change the last question didn't ask about, which closes the gap the intent describes. It doesn't add any new surface.

- **Tampering and elevation (the refusal):** the check runs after `by_refusal`, `agent_refusal` and `way_refusal`, and before `_begin_pull()` and any state write (`train.py:896`). That matches the intent's constraint, and `test_begin_by_person_refuses_a_change_its_question_didnt_cover` confirms it: nothing is pulled and no state file is written. It fails closed:
  - With a missing record, or one that won't read or parse, `read_shown()` returns `None`, so `uncovered(None, idents)` lists every ident and the begin is refused.
  - Matching goes through `names_change()`, never a string prefix. An empty ident matches nothing, and a digit ident is compared as an integer with the batch's full names.
  - `_train_begin()` has one caller (`cmd_train`), so no other path skips the check.
- **Repudiation and integrity (`_relanded_by_person()`):** the rewrite now also matches `by=person`, but it still needs the current train's `by == "person"` and a `relanded`, not-`joined` entry. It only rewrites the commit message (`--only` with no paths), so nothing staged goes in under `by=person`. The new equality check stops a rerun from amending again, and the test checks that through the reflog. The `signals=` value comes from `landed_signals_field()`, the fixed vocabulary 817 established. No path or decision text can reach the trailer.
- **Information disclosure:** the refusal text names only the change idents the person typed, plus fixed words. No secrets or paths appear in the code, tests or artifacts.
- **Destructive operations:** none are new. The amend is still gated by the person's train and the `relanded` flag.
- **Dependencies:** none were added.

**Medium, Low and Info:**
- *Info:* the refusal checks that each change was in the batch, but not how recently the question was asked. A stale record from an old question still covers its batch. This is not a regression, because the existing `checks_sha` comparison and the landing skill's "record before asking" flow bound it. It's outside this intent's scope, so it is not raised.
- *Info:* the test helper `asked_about()` in `tests/train_driver.py` writes `LAND_SHOWN` directly into a temporary repo's slot dir. It is test-only and never reaches a real host's common dir.

**What is done well:** the change pulls the one comparison out into `uncovered()`, and both `way_refusal()` and the new refusal use it, so the two can't drift apart.

**What I checked:**
- I read `intent.md`, the full diff of `train.py`, `landing.py`, the docs, `train_driver.py` and the test changes, along with `read_shown()`, `names_change()` and `_train_begin()`'s callers.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, `Scope: round`, exit 0). I didn't run the gate myself, and I ran no tests.
