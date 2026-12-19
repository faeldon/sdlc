Change 471 is built and left uncommitted for your review. The full gate passed: 7241 tests passed and 69 were skipped, with ruff and plugin validation clean. I didn't touch the register.

**What it fixes:** an empty `- FINDING:` from a reviewer no longer goes into the ledger. And an escalation whose only reasons point at ledger lines you've already answered now shows as Ready, on the board and in `status`, instead of sitting under Needs you.

**Plan:** this is a Tier 1 change, but it touches four code files, so I wrote `plan.md`. After the build I updated it to match what I actually did: I dropped two helper names it had listed and added `ledger_refs()` and passing `refs` to the board card.

**Slices built**
1. **An empty finding files nothing.** `raised_findings()` in `factory.py` now skips a finding whose text is only `none` (any case, any punctuation around it) or nothing, through a new `no_finding()`. Since it files no ledger line, `verdicts` lists none either.
   - Test `test_a_none_finding_files_nothing`: `none`, `None.`, `- none`, an empty finding and a backticked `NONE` file nothing, while a real finding beside them is still filed as D1. It failed first with six lines filed.
2. **An escalation on answered lines reads as ready.**
   - `factory_records.reading()` now returns `refs`: the `D<n>` ids the decision's `- ESCALATED:` lines name, each marked ticked only if the ledger has it answered by you or by autopilot. A line the approver settled, a superseded line, or an id missing from the ledger doesn't count as ticked.
   - `card_reading()` passes `refs` on to the board.
   - `needs_of()` drops "read the escalation" when every ref is ticked. Anything else still open (a line, a look, a gate reason, a Reconsider section) still shows as its own need.
   - `reasons()`, which tests pin to a matching function in `factory.py`, is unchanged.
   - Tests: six new cases in `test_needs_of_an_escalation_by_its_reasons`, and `test_an_escalation_on_answered_lines_is_ready`. On an answered finding the board card is Ready and `status` lists it under Ready. On an open finding, or an id the ledger lacks, it stays under Needs you. Both failed before the fix.
   - I had expected the reconsider case to also show "read the escalation". That was too strict, because "reconsider the approach" already keeps it under Needs you, so I fixed the test rather than the code.
3. **The approver's prompt.** One sentence in `approver.md`: a line already ticked is answered and is no reason to escalate, unless the build doesn't follow it. Only removing that sentence would break it, so it's checked in `checks.md` rather than by a suite test.

**`notes.md`:** nothing left there.

The intent's open question (should `verdicts` reject an escalation that names a ticked line, so the run mends it?) is still open: this change only fixes how it reads.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest tests/test_factory_decisions.py::test_a_none_finding_files_nothing tests/test_factory_decisions.py::test_findings_are_filed_once_in_every_shape -q
$ uv run --group dev pytest tests/test_sdlc.py::test_needs_of_an_escalation_by_its_reasons -q
$ uv run --group dev pytest tests/test_board.py::test_an_escalation_on_answered_lines_is_ready -q
$ tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A ledger line already ticked, a finding'"'"'s included, is answered: it is no reason to escalate'
$ uv run --group dev ruff check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_sdlc.py tests/test_board.py tests/test_factory_decisions.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_sdlc.py tests/test_board.py tests/test_factory_decisions.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 471
```
