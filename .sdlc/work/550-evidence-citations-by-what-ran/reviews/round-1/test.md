VERDICT: CHANGES

- CHANGE: tests/test_evidence_record.py:2323: The new readings for R4 (chain split), R5 (inside an unsplit call) and R6 (backslashes) are asserted only on invented replies and calls. A change to what reads agent-written text needs tests built from real ones, several shapes of each, and `replay.py` only prints the never-ran verdicts without failing on them. The older 248 and 327 fixtures cover parts and a leading `cd`, not these three. Add one test of citation and call pairs copied from history, in neutral form. Take them from the committed `runs/never-ran.jsonl` lines that now pass (the builder reports all 30 do), including shapes for chain, inside-a-call and backslashes where history has them, plus 274's `;` chain run as separate calls. Assert that each gives no problem.

## Notes

**Requirement coverage**
- R1 to R6 and R9 each have a named test that the old judge or a broken reading would fail. The builder reports seeing each one red. For R3, the old judge already held the rule.
- R7, R8, R10, R11 and R14 are covered by the kept and edited tests.
- R12, R13, R15 and R16 are covered by `checks.md`.
- R5's negative cases are thorough: an argument, a quoted string, a heredoc body, an array, a comment and an open quote.

**`checks.md`, read and not run**
- *The committed records replay*: should pass, and writes only to a scratch folder. It guards against a regression, and a stricter judge would fail it. It counts 0 records as a failure, so it can't pass on empty history. Its never-ran section is print-only.
- *The wording rules are gone*: should pass (the diff shows the names removed, and the builder reports 1762 to 1549 lines). It fails without the change.
- *The prompts are shorter*: should pass, and fails without the change.
- *The docs match*: should pass, and fails without the change. It squeezes whitespace, so a rewrap won't break it.

**Nits**
- NIT: tests/test_evidence_record.py:2398: `NOT_INSIDE` and `INSIDE` have no `$((…))` case, so nothing pins the arithmetic branch of `_nested()` (`command[i : i + 2] != "(("`) {tests S med}
- NIT: tests/test_evidence_record.py:2272: the leading-`cd` test tries `&&` and `;`, never the newline form that `LEADING_CD_RE` also drops {tests S low}

**The run**
- `build/round-1.gate.md` records `GATE: PASS` for `./check.sh --round`, `Exit: 0`, `Scope: round`. Its saved tail shows only the plugin validation, so it gives no test count.
- I ran `uv run --group dev pytest -q tests/test_evidence_record.py -n "${SDLC_CPUS:-2}"`: `112 passed in 76.86s`.
