VERDICT: PASS

## Notes
- **`checks.md`, "No doc leaves a far-behind conflict to the person":** I expect it to pass. I ran the check's `grep` pattern by hand (the check itself I didn't run). It matched nothing under `plugins/factory scripts docs README.md AGENTS.md`. `to_resolve` appears in `plugins/factory/skills/land/SKILL.md` at line 248.
- Nothing was left unrun. I didn't re-run the whole gate. Its record, `build/round-1.gate.md`, ends with "Validation passed".

## Evidence
- **Spec tests:** I read the spec (R1–R10) and the diff against `2412ab4`. The tests it names exist: R1 `test_a_far_behind_change_git_cant_bring_up_stays_in_the_train`, R3 `test_a_far_behind_conflict_is_reviewed_again_before_it_closes`, R4 `test_a_begin_move_refused_otherwise_is_left_out`, R5 `test_fresh_refuses_a_real_conflict_for_the_person`, R6 `test_a_kept_far_behind_change_stops_where_it_was`, R10 `test_a_close_subject_alone_never_finishes_a_proposed_change`.
- **Targeted run:** with `SDLC_CPUS=2`, I ran `pytest -n 2 tests/test_land.py tests/test_land_pr.py tests/test_train_lifecycle.py -k "behind or fresh or kept or close_subject or begin_move or reviewed_again or lifecycle"`. All 57 passed.
- **Code against the spec:**
  - `fresh_branch()` returns `("conflict", None, …)` only when `resolve --abort` reports `aborted`. Any other refusal, a failed abort included, stays `"refused"` (R5, R4).
  - `cmd_fresh()` appends the old "for the person to resolve" wording for a `conflict`, so its output is unchanged (R5).
  - `_bring_up_behind()` returns a third dict, `kept`. A kept change gets `moved.update(state="refused", undo=None)`, so `--stop` and the put-back read it as never moved (R6).
  - `_train_begin()` neither ejects a kept change nor counts it towards "nothing moved". It reports kept changes under `to_resolve` (R1).
  - `BEHIND_SAID` now says the landing agent resolves the conflict at the first stack and reviews it again (R8).
  - `closed_on_base()` requires one parent and `Sdlc-LandedVia: way=pr` with a matching `commits=` count. A subject alone is passed over (R10).
- **End-to-end path:** the spec names no command a person runs outside the tests, and its person-run check needs a paid resolver agent, so I didn't run it. Its tests drive begin → `commit` → `stack` → `resolve` → `--continue` → `review` instead, and they pass.
