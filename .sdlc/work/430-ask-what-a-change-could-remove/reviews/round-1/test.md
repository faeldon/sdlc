VERDICT: PASS

Every requirement has a test or a check that fails without it. I read the gate's record, the diff and `checks.md`, and ran nothing myself.

## Notes

- **The gate is green.** `build/round-1.gate.md` has `GATE: PASS`. Attempt 1 failed on `tests/test_config_resolution.py::test_the_plugin_intent_keeps_the_sections_hosts_mirror` (`1 failed, 6515 passed, 76 skipped`). The builder then added "Adds or removes" to that test's expected heading list, and Attempt 2 passed with `Exit: 0` and `Tree: unchanged`. That edit is right: R1 deliberately adds the heading.
- **R6–R10 have named tests in `tests/test_retro.py`.**
  - The R6 tests cover a repeat found, a month apart not counted, the hotspot cut-off, and tests and records left out. A further test covers a window under three changes, where `count` is null with its reason. The repeat test also asserts the run is read-only.
  - The R7 tests cover a two-link chain, with a single link not counted, and blame's rework questions never counted. The fixture first checks that `rework_questions` is non-empty, so the test can fail.
  - The R8 tests build real git history through `_hand` and `_record`. They assert exact `added` and `removed` lists, the `missing_at` field, the plugin's own files counted only when `_own_repo` is true, and `at_start` null with no start commit.
  - The R9 test asserts both new `unmeasured` entries.
  - The R10 tests check `insight_bundles()` and `render_report()`.
- **R1–R5, R11 and R13 are acceptance checks in `checks.md`.** I read each one and did not run any. None would pass without the change, and none writes to the tree.
  - R1 and R4 squeeze whitespace before grepping, so a rewrap of the multi-word phrase doesn't break them.
  - I confirmed by grep and by reading the diff that the phrases they look for are in the files. `scripts/sdlc.py` still has `"headings": ("Problem", "Outcome", "Open questions"),` once. `guide/process.md` has the new heading and no other line containing the phrase.
  - R2 also rests on the unchanged `tests/test_evals.py`, which builds every fixture and runs `vet --strict` on each.
- **R12 is done.** `.sdlc/setup.json` is modified, and D1 is answered: the person ran `record`. The gate's `test_this_repos_setup_record_is_current` passes in Attempt 2.
- **No reader of agent-written text is added.** `repeat_runs`, `rework_chains` and `bullet_leads` read git, config and doc text, so the real-reply rule doesn't apply.
- **Test command:** none run by me. The count comes from the gate record: `6515 passed, 76 skipped` on Attempt 1, which had the one failure above, and Attempt 2 exited 0.

- NIT: tests/test_retro.py:7228: `_patches` names its changes `NNN-patch-N` and the R6 tests assert exact name lists, so changing that naming breaks several tests at once. A shared constant or a derived expectation would make the intent plain. {tests S low}
