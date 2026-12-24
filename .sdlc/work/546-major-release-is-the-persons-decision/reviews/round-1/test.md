VERDICT: CHANGES

- CHANGE: tests/test_release_units.py:447: the new test was inserted between `@pytest.mark.portable` and `def test_release_one_unit`. The mark now belongs to the new test, and `test_release_one_unit` no longer runs in CI's Windows job (`pytest -q -m portable` on it reports `1 deselected`). Give each of the two tests its own `@pytest.mark.portable`.
- CHANGE: tests/test_metrics.py:2384: R18 narrows a reader of agent-written specs, but it is tested only on an invented spec. Add a case copied from a real one, `.sdlc/work/048-architecture-indicators/spec.md` at `598fcc26f`. There, plain item 5 wraps as `... Size (R2) and growth (R6,` / `   R7) stay on the retrospective's window.` inside a plain-numbered list. Keep its neighbouring items, and assert that every item is read as `R<n>` and that the `R7)` line stays in item 5's text. Mark the R18 tests `@pytest.mark.portable`, as the spec asks of new tests of pure functions.

## Notes

**Coverage.** Each requirement has a test or a check that would fail without it, except R7 and R9. Those two keep existing behaviour, so their tests guard against a regression.

| Requirement | Covered by |
|---|---|
| R1 | the `IMPACTS` pin and the feature map test |
| R2 | `test_an_impact_major_in_history_reads_as_breaking` and `test_a_breaking_change_is_counted_as_itself` |
| R3 | all four in-flight cases, each with its own test |
| R4 | the refusal, the unchanged bytes and the rerun once shipped |
| R5 | the `sync` label swap |
| R6, R8 | the parametrized version and due cases, and the unit case |
| R10, R11 | the whole notes text in three cases, then the tag, commit and changelog |
| R12 | late changes, with and without the approved heading |
| R13 | each null case, a filled section, units and pull requests |
| R14 | the `drift` override |
| R15 | the land, train and autopilot tests moved to `breaking`, and `=major` refused |
| R16, R17 | `checks.md` |
| R18, R19 | their parametrized tests |

The two new refusals, at `ship` and at `train --begin`, each say how to fix the input, and a test asserts it.

**`checks.md`, judged by reading (neither was run):**
- **The docs name breaking:** I expect it to fail without the change and pass with it. It only reads files.
- **No skill offers major:** I expect the same. It only reads files.

**The run.** `build/round-1.gate.md` records `Verdict: PASS`, `Command: ./check.sh --round`, `Scope: round`, `Exit: 0`. The last 80 lines it keeps show only the plugin validation, so I found no test count in it. The one test command I ran was `uv run --group dev pytest -q -m portable tests/test_release_units.py::test_release_one_unit`, which gave `1 deselected`.

- NIT: tests/test_metrics.py:2379: no case has a marked or unindented `R<n>` item after a numbered one, so dropping the `REQ_WRAPPED_RE` half of the new condition would likely go unnoticed {tests S low}
- NIT: tests/test_release_pull_request.py:839: the first `shown = _check(root, capsys)` is overwritten before it is read {tests S low}
