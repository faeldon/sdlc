I added the rule about finding lines to the approver's prompt. The new test failed before the change and passes after it. I didn't run the whole suite; the round gate runs it next.

This is a Tier 1 change touching two files, so there's no `plan.md`, `checks.md` or `notes.md`. Nothing is committed.

**What changed**
- **`plugins/factory/agents/approver.md`, *What you're given*:** a new sentence says an unticked ledger line whose parentheses end `finding` (e.g. `(builder round 2, finding)`) is an agent's note raised with `- FINDING:`. It asks nothing of the build, the landing's question shows it, and its yes records it seen. It is neither a blocking decision nor a default: never a reason to escalate, never an `- ESCALATED: D<n>:` line, never a look, and never listed under *Decisions to confirm*.
- **Same file, *ESCALATE* paragraph:** the reason now reads "a blocking decision (never a `finding` line) in `decisions.md` still unticked".
- **`tests/test_skills.py`:** added `test_the_approver_never_escalates_on_a_finding_line`, next to `test_the_approver_weighs_each_open_default`. It checks the flattened prompt for "parentheses end `finding`", the full "neither a blocking decision nor a default: … *Decisions to confirm*" clause, and the reworded ESCALATE phrase.

**Checking the test can fail**
- **Before the change:** the test failed on its assertion, because the prompt had neither sentence yet.
- **Approach, ESCALATE rule:** I removed "(never a `finding` line)" from the ESCALATE paragraph, and the test failed on the `a blocking decision (never a \`finding\` line) …` assertion. I put it back and the test passed.
- **Approach, finding-line rule:** I removed "never a reason to escalate," from the new sentence, and the test failed on the "neither a blocking decision nor a default: …" assertion. I put it back and the test passed.
- **Outcome "`./check.sh` passes":** proved by the round gate, not by a test here.

**Tests run:** the new test plus the two approver tests beside it, 3 passed. `ruff check` and `ruff format --check` on the test file are clean.

**Docs:** no count or list changed. A search found no other doc, README or plugin file that repeats the old ESCALATE wording.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest tests/test_skills.py::test_the_approver_never_escalates_on_a_finding_line tests/test_skills.py::test_the_approver_weighs_each_open_default tests/test_skills.py::test_the_approver_doc_offers_confirm -q
$ uv run --group dev ruff check tests/test_skills.py && uv run --group dev ruff format --check tests/test_skills.py
$ ! git grep -n "blocking decision in \`decisions.md\` still unticked" -- docs README.md plugins AGENTS.md
```

I fixed the one failure the round-1 gate showed. The rest of the suite passed in that run: 6718 tests, 68 skipped. I didn't run the whole suite again; the gate reruns it.

**What failed:** `tests/test_skills.py::test_the_build_session_brings_the_persons_decisions_to_them` was an existing test that still looked for the approver prompt's old wording, "a blocking decision in `decisions.md` still unticked". The approved Approach changes that phrase on purpose. My search last round missed this test because it didn't cover `tests/`.

**Fix:** that test now looks for the new wording, "a blocking decision (never a `finding` line) in `decisions.md` still unticked". I changed nothing in the prompt or the gate's config. The only other place with similar wording is the docstring at `factory.py:4766`, which describes the `decide` step rather than the approver's rule, so I left it.

**Tests run:** the updated test and `test_the_approver_never_escalates_on_a_finding_line`, 2 passed. Ruff is clean on the test file. A search now covering `tests/` as well finds no remaining copy of the old wording.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest tests/test_skills.py::test_the_build_session_brings_the_persons_decisions_to_them tests/test_skills.py::test_the_approver_never_escalates_on_a_finding_line -q
$ uv run --group dev ruff check tests/test_skills.py && uv run --group dev ruff format --check tests/test_skills.py
$ ! git grep -n "a blocking decision in \`decisions.md\` still unticked" -- tests docs plugins README.md AGENTS.md
```
