Round 2 is built: `/sdlc:bug` now takes `--retag <id> <tag>`, as you decided for D2. The changes are uncommitted for `/sdlc:ship`. The named tests pass (519); I didn't run the whole suite and left that to the gate.

**Slice: `--retag` on `/sdlc:bug`**
- **Red:** I added `test_retag_is_a_flag_on_bug_alone` to `tests/test_skills.py` and ran it first. It failed for the expected reason: the argument hint had no `--retag <id> <tag>`.
- **Green, `skills/bug/SKILL.md`:**
  - The argument hint and description name `--retag <id> <tag>`.
  - "What the argument is" reads it beside `--retire`, before a bare id.
  - Step 2 has a new `--retag` bullet. It goes straight to the retag without asking retire-or-retag. The tag is `idea` or `bug`, whichever kind the entry isn't, and a missing or wrong tag is asked for.
  - A bug turned into an idea loses its `Severity:` and `Introduced by:` lines. An idea (or older `[seed]`) turned into a bug needs a severity, which is asked for from `severities` and never picked. A nit is never retagged.
  - The bare-id Retag bullet points to the same rule, so both ways of retagging change an entry's lines the same way.
  - The approval question and the `Update <id>` commit are unchanged, with no new `Bash` rule and no `sdlc.py` change.
- **What the test proves:** the hint and description name the flag, the flag is read before a bare id, its bullet asks no other question and names `idea`, `bug`, `Severity:`, `severities` and `[nit]`, the approval question `Retag <id> as [<tag>] and commit it as "Update <id>"?` is unchanged, and `/sdlc:idea` has no `--retag` anywhere.
- **Docs:** README and FEATURES name `--retag <id> <tag>` beside `--retire`. In REFERENCE, the flag sentences are now their own paragraph after the Bugs paragraph, and say how `--retag` works.

**Round-1 nits from `decision-1.md`**
- **Code reviewer (`RETIRE_WORDS` pinned only half the wording):** `test_retire_is_a_flag_in_both_skills` now checks each skill's whole description sentence, ending included: "with no edit-or-retire question" for idea, "with no retire-or-retag question" for bug.
- **Docs reviewer (REFERENCE sentence hard to find):** done, as above. I placed the paragraph after the whole Bugs paragraph rather than splitting it, which would have left "`sdlc.py bugs` lists them" with nothing for "them" to refer to.

**`plan.md`:** I added a "Round 2" section covering the slice, the test, the doc edits and both nits; the rollback is unchanged. There is no `notes.md`, and `evals/` needed nothing because no fixture mentions retiring or retagging.

- DECISION: [default] When `--retag` turns a `[bug]` into an `[idea]`, drop its `Severity:` and `Introduced by:` lines and keep `Paths:` and `Theme:`. Going ahead unless told otherwise.
  - OPTION: drop the bug-only lines — an idea carries no severity, and nothing would count it as a bug; anyone who had confirmed `Introduced by:` loses that record
  - OPTION: keep every line — nothing is lost; the idea is left holding lines only a bug uses
  - WHY: the skill already says only that an idea becoming a bug gains its `Severity:` line; the reverse is the matching rule.
- DECISION: [default] `--retag` refuses a `[nit]` ("never retagged: say so and stop"). Going ahead unless told otherwise.
  - OPTION: refuse a nit — matches today's retag text, which covers only bug↔idea (or `[seed]`)
  - OPTION: allow a nit to become an idea or bug — more flexible, but it widens retagging past what the skill does today
  - WHY: the existing Retag bullet names only bug↔idea, and D2 asked for a flag, not new retag paths.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_skills.py -k "retag_is_a_flag or retire_is_a_flag"
E       assert '--retag <id> <tag>' in "[what broke, an entry's id to retire or retag, --retire <id> <reason> [why], or a review report's path]"
tests/test_skills.py:393: AssertionError
FAILED tests/test_skills.py::test_retag_is_a_flag_on_bug_alone - assert '--re...
1 failed, 2 passed, 498 deselected in 0.35s
exit: 1

(This was the red run. The command was piped through `tail`, so the `exit: 0` the shell printed was `tail`'s. The line above is pytest's result as its output shows it: 1 failed.)

$ uv run --group dev pytest -q tests/test_skills.py
501 passed in 2.69s
exit: 0

$ uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py
519 passed in 4.13s
exit: 0

$ uv run --group dev ruff check tests/test_skills.py && uv run --group dev ruff format --check tests/test_skills.py
All checks passed!
1 file already formatted
exit: 0
