VERDICT: PASS

Every requirement from R1 to R17 maps to a test or a check that would fail without it. I read the spec's R1–R17, the gate record and `checks.md`, and spot-read the UI tests. I also checked that each named test exists.

The gate record `build/round-1.gate.md` shows Attempt 1 as PASS (`./check.sh`, exit 0, tree unchanged). It lists no test count, so I can't quote one. I ran only the three files whose tests I read most closely, with `SDLC_CPUS=2`: `tests/test_patch_round.py`, `tests/test_factory_depth.py` and `tests/test_factory_ui.py`. 171 passed. I didn't run the other changed test files (`test_land.py`, `test_board.py`, `test_preflight.py`, `test_skills.py` and the train tests); they are covered only by the gate.

- **R1–R4 (landing):** The tests named in the spec exist in `tests/test_land.py`. `test_the_landing_behaviour_review_still_runs_when` is parametrized over all ten broken-condition cases the spec lists (`resolved`, `light`, `changes`, `no-reply`, `unrun`, `patched-by-person`, `patched-by-train`, `no-gate`, `red-earlier-round`, `red-train-entry`).
- **R5–R8 (patch rounds):** `test_a_patch_round_is_reviewed_by_the_roles_it_answers`, `test_a_train_round_is_reviewed_by_its_kept_roles` and `test_an_empty_or_gate_fault_patch_round_is_not_reviewed` are in `tests/test_patch_round.py`.
- **R9–R11 (light depth):** `test_the_light_depth_runs_no_test_review` and `test_a_light_runs_old_test_replies_never_deepen_it` are in `tests/test_factory_depth.py`.
- **R12–R16 (UI reviewers):**
  - R12: `test_a_ui_change_shoots_its_base_once` covers a failing shoot still starting the builder, and the base record's `problem` reading "exited 3".
  - R13–R14: the left-out test uses a fake `claude` and asserts no session started. It also checks the record is vouched, `missing` and `panel.left_out`, and `runs/step.md`. Separate cases cover one changed byte, no base set, a landing round and a forged record.
  - R16: the build question's UI clause has its own test.
  - R15: the new test is in `tests/test_preflight.py`; I read the diff stat, not the test.

Notes:
- The new `checks.md` section, *The docs name the trimmed panels*, is sound. Each `grep -Ez ... && false` fails the check only if a phrase that should be gone is still there. A missing phrase in a `&&` list is ignored under `set -e`. The space class matches across a rewrap, and the final plain `grep` for "screenshots match the base's" fails when the phrase is absent. It runs no suite command and leaves the tree unchanged. I expect it to pass: the README holds that phrase once, and its diff shows the rewording. I didn't run it.
- Not exercised by a named test I read: R3's board label (`tests/test_board.py`, 38 lines added) and R15 (`tests/test_preflight.py`, 22 lines added).
