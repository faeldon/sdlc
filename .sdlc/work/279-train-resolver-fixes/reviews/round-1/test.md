VERDICT: PASS

The new tests cover both outcomes the intent names, and each would fail without the change. The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh`, exit 0, 336s). I didn't run any tests myself.

## Notes

- **Outcome 1, the briefs' Edit-tool sentence:** the section in `checks.md` greps both briefs for the exact sentence. It fails if the sentence is removed, it only reads the tree, and the sentences in the diff match its patterns. I expect it to pass.
- **Outcome 2, a sed backup named in the refusal:** `test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on` is parametrised over `-E` and `.bak`. It asserts the refusal says "sed backup", that the plain line carries `rm -- README.md<suffix>`, and that the train reads `eject`. Without `_sed_backups` the "sed backup" assertion fails.
- **Outcome 3, `failed` clears when the step later succeeds:** the same test deletes the backup, runs `resolve --continue`, and asserts `failed` is None and the train's next reading is not `eject`. `test_a_rerun_commit_that_lands_clears_the_trains_refusal` uses a real `commit-msg` hook that refuses, then removes it, and checks the same clearing after `land`. Both fail without `_train_cleared`.
- **Independence:** the hook lives in the per-test scratch repo and is removed in the test. The tests share no state.

- NIT: tests/test_train.py: the intent's constraint "an ejection the person chose is never undone by a later success" has no test. `train_names()` returns None for a non-live change, so the code holds, but a test that ejects, then runs `resolve --continue`, and asserts the change stays ejected would pin it. {tests S med}
- NIT: tests/test_train.py: the `-e` suffix and a refusal mixing a stray edit with a sed backup are untested. The mixed case has its own `"; ".join` branch in `cmd_resolve`. {tests S low}

Tests run: none by me. The gate's record is the suite's result.
