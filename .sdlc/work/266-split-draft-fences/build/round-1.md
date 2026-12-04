I found the cause and fixed it: a spec-writer's reply that wraps the whole draft in a fence now splits into the draft and the questions its author meant. Nothing is committed.

**The cause.** The files kept in `runs/` came from the recheck and split cleanly, so I took the two raw first replies from the spec-writers' session transcripts. Both 240 and 246 wrapped the whole draft in a ` ```markdown ` fence opened before the frontmatter. After it came the fence's closing line, a blank line, `---`, then the questions. `split_draft()` only tracks fences from the end of the frontmatter, so it never saw the wrapper open. It read the closing ` ``` ` as a new fence opening, which put the `---` "inside" a fence, so there was nothing to split on. The questions and the closing fence ended up in the draft, and no questions file was written. 246's draft also had ` ```bash ` blocks; under standard Markdown their bare closing lines would end the wrapper early, so the fix can't just follow fence nesting. A fence in the notes, which is what the bug report blamed, was not the cause.

**The fix** (`plugins/factory/scripts/factory.py`). A new helper, `_wrapped_end()`, handles the wrapped case. When the last line before the frontmatter opens a fence, the draft ends at the first line that would close that fence and is followed, past blank lines, by a bare `---` or the end of the reply. The questions are what follows that `---`. If the wrapper never closes, the old rule applies. The draft is still a slice of the reply's own characters, and a `---` inside a fence is still part of the draft. The docstring says all this. Autopilot's intent-writer uses the same function, so it gets the fix too.

**Tests added** (`tests/test_factory_agent.py`), all marked portable:
- `test_split_draft_reads_a_draft_wrapped_in_a_fence`: one case in 240's shape and one in 246's (wrapped, with a ` ```bash ` block inside). Each checks the draft, the questions and the preamble come out exactly.
- `test_split_draft_wrapped_edges`: a `~~~~` wrapper with no questions after it gives no questions, and an unclosed wrapper falls back to the old rule.
- Before the fix, three of these four cases failed because the questions were merged into the draft. The unclosed-wrapper case already passed; it stays as a guard. After the fix, all 11 `split_draft` tests pass.
- On the two raw replies, the split is now 301 draft lines and 34 lines of questions for 240, and 239 and 9 for 246. Before, it was 338 and 251 draft lines with no questions.

**Tests run:** `tests/test_factory_agent.py` and `tests/test_modules.py` together, 176 passed. Ruff check and format check are clean on both files. I did not run the full suite.

**Plan and notes.** There is no `plan.md`: this is Tier 1 and touches only two files. `notes.md` explains the cause and has one open follow-up: the spec-writer's prompt could ask for an unwrapped draft, since both writers wrapped theirs and 240's person had to ask for the fence to be removed.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_agent.py -k "split_draft"
$ uv run --quiet python -I /tmp/s266/run.py /tmp/s266/240-text1.md /tmp/s266/246-text1.md /tmp/s266/240-text2.md /tmp/s266/246-text2.md
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_agent.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_agent.py && uv run --group dev pytest -q tests/test_factory_agent.py tests/test_modules.py
