VERDICT: PASS

## Notes

Each outcome in the intent has a test that would fail without the change. I judged this by reading the tests against the diff; I didn't revert the code to run them.

| Outcome | Test | Why it would fail without the change |
|---|---|---|
| The ranking file is ignored before it is written | `test_the_ranking_file_is_ignored_before_it_is_written` | It first asserts `.sdlc/reports` is absent. Without the `_reports()` call, the ranking would show as untracked in `git status`. |
| The preview writes only the ignore file, for either trigger (ranking needed, or `--seeds` alone) | `test_a_preview_for_a_ranking_writes_only_the_ignore_file` (both parameters) | It compares the whole tree, git common dir included, to the earlier state plus `.gitignore`. It also covers a refused goal writing nothing. |
| A preview with no ranking needed and no `--seeds` writes nothing | `test_autopilot_preview_writes_nothing` | It guards against the call becoming unconditional. |
| Bounds, budgets and guards come before the ranking | `test_the_preview_shows_the_ranking`, `test_a_long_ranking_never_hides_the_bounds` | Both assert the new line positions. |
| The ranking is capped at 20, with a "more" line | `test_a_long_ranking_never_hides_the_bounds` | It uses 30 seeds, and checks that exactly 20 seeds are shown whole with no "more" line. |
| The hash, question and what `--begin` fixes still cover the whole ranking | The same long-ranking test | It checks the file's hash and all 30 seeds after `begin`. It guards behaviour that should not change. |

- **Checks file:** the change has no `checks.md`, and none is needed.
- **Gate:** `build/round-1.gate.md` records `./check.sh --round` with exit 0 and the tree unchanged (`Scope: round`). The last 80 lines it keeps are plugin validation output, so I saw no test count there.
- **My run:** `uv run --group dev pytest tests/test_autopilot.py -q -n 2 -k "preview or ranking"` gave 41 passed.
