VERDICT: PASS

The end-to-end behaviour matches the spec. I found no change to raise. The rework made the three docs edits that were kept last round, so I'm not raising them again.

## Notes

- **Round 2 rework:** `docs/REFERENCE.md` now carries the third exception on the `read the escalation` rule (line 1028) and the `none`-finding note in Findings. `plugins/factory/README.md` has the matching note at line 861. This is the wording the kept changes asked for.
- **Grammar:** The `read the escalation` sentence now reads a little awkwardly, because "and not every `D<n>`…" follows a comma-and-"and" clause. The meaning is correct, so I'm not raising it.
- **End-to-end path:** The spec names no command a person would run. I ran the closest path, which is the change's own tests. They cover:
  - a `none` finding filing nothing;
  - a real finding still being filed;
  - an escalation on ticked `D<n>` lines reading as ready on the board and in `status`.

  All 4 passed.
- **Gate:** Round 2's gate record (`build/round-2.gate.md`) is `GATE: PASS` with `Scope: round`. I didn't rerun it.
- **`checks.md` has one check: "The approver is told a ticked line is no reason to escalate".**
  - **Check text:** it greps `approver.md`, with whitespace collapsed, for `A ledger line already ticked, a finding's included, is answered: it is no reason to escalate`.
  - **Expected result:** I expect it to exit 0. `approver.md` lines 51–52 contain that sentence, and it wraps across a line break that the whitespace collapse joins.
  - **My mistake:** I ran the check's command once by accident. It exited 75 because the machine's slots stayed short, so it never ran. I'm not citing it as evidence.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_board.py::test_an_escalation_on_answered_lines_is_ready tests/test_factory_decisions.py::test_a_none_finding_files_nothing tests/test_factory_decisions.py::test_findings_are_filed_once_in_every_shape tests/test_board.py::test_an_answered_escalation_is_ready_to_ship
$ grep -n "already ticked" plugins/factory/agents/approver.md
```
