VERDICT: PASS

The change does what the intent's Approach says. The three changed test files pass (71 tests). The new `Docs review` case and `test_rows_keeps_a_closes_row` pass when run by name. Outside `.sdlc/work`, only files under `tests/` differ from the rebase point.

## Notes

- **The `EVIDENCE` import check in `checks.md`** (not run): I expect it to exit 0 and leave the tree unchanged. The diff adds `from factory_helpers import EVIDENCE` as a whole line in `tests/test_decision_alternatives.py` and removes the only `EVIDENCE = ` line shown for that file. The shared `EVIDENCE` in `tests/factory_helpers.py` has the same value as the deleted copy.
- **Suite:** the gate record, `build/round-1.gate.md`, is `GATE: PASS` with `Scope: round` (`./round-check.sh`, exit 0). It is not a run of the whole `./check.sh`, which the landing's gate covers. I did not run the whole suite.
- **Uncommitted files:** the worktree shows modified run records under `.sdlc/work/340-test-helper-tidies/`. They are not part of the reviewed diff.

## Evidence

$ cd <path-to-clone> && PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest tests/test_decision_alternatives.py tests/test_records_ledger.py tests/test_findings.py -q -n auto -p no:cacheprovider

$ cd <path-to-clone> && PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest "tests/test_findings.py::test_the_note_says_whether_each_pass_ran" "tests/test_records_ledger.py::test_rows_keeps_a_closes_row" -v -p no:cacheprovider

$ cd <path-to-clone> && git diff --stat 31851de9925d686050fd585c922bc0db05920f5c...HEAD -- . ':!.sdlc/work' ':!tests'; grep -n "PASS_LINES\b\|DOCS_RE\b" scripts/sdlc.py; grep -n "def _closes_line" -A8 plugins/factory/scripts/factory.py; grep -n "^EVIDENCE" -A2 tests/factory_helpers.py; git status --short
