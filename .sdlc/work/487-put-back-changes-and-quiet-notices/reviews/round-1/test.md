VERDICT: PASS

Every Outcome has a test that fails without the change. I didn't run any tests myself. I relied on the gate's record and my reading of the diff.

## Notes

- **Put-back change (Outcome 1):** `test_a_put_back_change_names_the_factory_s_landing` (`tests/test_board.py`) covers it for both `status` and the board. It checks four cases:
  - A put-back change names `/sdlc-factory:land 033`.
  - A change shipped by hand names `/sdlc:close 067`.
  - Once a `Close` commit for the put-back change is on the base, it goes back to `/sdlc:close`.
  - The board's `next` matches `status` in each case.
  - Removing `put_back()` or `rec["put_back"]` would break the first assertion.
- **Pinned copy:** `test_landed_tip_is_the_factorys` (`tests/test_modules.py`) pins the copied source of `landed_tip` and `frontmatter` against the factory's. It also checks five tip shapes against both implementations: `by=person`, `by=auto` with no trailing newline, shipped by hand, not at `stage: shipped`, and no intent.
- **Hook (Outcome 2):** `test_a_clone_beside_an_older_install_is_never_told` (`tests/test_update.py`) first shows the cached copy does say its line. It then shows the clone's hook and `status` print nothing about version 1.10.0, and no network call is made. The plan says no code changed here, so the test pins existing behaviour. It would fail if the `in_place()` guard were removed, so it can fail.
- **Rules note once (Outcome 3):** `test_agent_says_a_newer_claude_once_per_version` (`tests/test_machine.py`) checks four things:
  - The first exit says the note.
  - The second exit under the same version is None.
  - `seen_note` still reads `version`.
  - A newer version is told once more.
  - The second exit also depends on `command_slots()` keeping `told` when it rewrites the file, so that case is covered too.
- **Bound (Outcome 4):** `STEP_GIT_BOUND` is 171, which is 156 plus 10%, rounded down. The comment says the new measure, the date and the reason. `test_a_green_train_of_three_gates_once` is the test that enforces it, and the gate passed.
- **Gate:** `build/round-1.gate.md` reads `GATE: PASS`, `Command: ./check.sh --round`, `Scope: round`, `Exit: 0`.
- **`checks.md`:** none exists, and none is needed. Everything is covered by suite tests.
- **Reader of agent-written text:** not applicable. The change reads git commit messages and `intent.md` frontmatter, which are not agent replies.

- NIT: plugins/factory/scripts/factory.py:12664: a stray blank line was added after `LANDED = "Sdlc-Landed"`, unrelated to the change {style S low}
- NIT: .sdlc/work/487-put-back-changes-and-quiet-notices/plan.md:50: the Tests section names `test_status_names_land_for_a_put_back_change` and `test_board_names_land_for_a_put_back_change`. The built test is one, `test_a_put_back_change_names_the_factory_s_landing` {docs S low}
