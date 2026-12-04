The evidence check now accepts an absence check that its builder cites with a leading `! `. The new tests pass. The full gate also finished green, but its run moved to the background, so it is not in the cited evidence below. The work is uncommitted, as required.

**What changed**
- **A cited `! cmd`** (`plugins/factory/scripts/factory.py`) passes when the record's last run of plain `cmd` exited non-zero. It also passes when the builder ran `! cmd` itself and that exited 0. It fails on any other exit, for example `! git grep …` while a match remains. Whichever form ran last is the one judged.
- **Commands that never ran, or ran with no exit**, still fail, with or without the `!`.
- **Chained commands:** the same rule applies when the command was one part of a chained call, but only where the call's exit is that part's own exit. Otherwise the existing "doesn't tell" refusal stands.
- **Unchanged:** everything without a leading `! ` is judged exactly as before. So is the behaviour reviewer, and so are replies that have no evidence record.
- **The briefs:** `builder.md` and `resolver.md` each have a sentence telling the agent to run and cite a check whose success is a non-zero exit in the negated form, with the `! git grep -n "<old name>" -- docs` example. I also added the rule to the factory README's *Shown, not said* section, which describes the exit rule.

**The three nits taken in**
- **2026-11-22-12:** reflowed `cmd_ask()`'s docstring, including a second short-wrapped line in the same docstring.
- **2026-11-22-29:** the nit pass now works out each role's nit paths once, not once per earlier nit. It behaves the same.
- **2026-12-04-6:** `requirement_items()` now ends an item at a heading line of any level, as its docstring already said. A `#` that doesn't start a heading (such as "#3 of 4") stays part of the item's text.

**Tests added**, each seen failing first for the expected reason:
- **`test_a_negated_citation_expects_a_non_zero_exit`:** an expected exit passes, in plain, echoed-exit and negated runs. A remaining match fails. A command that never ran still fails, as does one with no exit, and a citation without `!` still fails on exit 1.
- **`test_a_negated_citation_of_a_part`:** the same rules when the command was part of a chained call, where the call's exit tells the part's. A pipeline still "doesn't tell", and the behaviour reviewer's rule is unchanged.
- **`test_the_evidence_prompts_ask_for_citations`** (extended): both briefs must carry the new sentence and the example.
- **`test_a_requirement_ends_at_a_heading`:** covers nit 2026-12-04-6.

**Named runs:** `tests/test_evidence_record.py` plus the heading test, 28 passed. Both touched test files ran earlier, 141 passed, before a format-only change. Lint and format are clean.

**plan.md** was written first; the only change since is the README line. Nothing was left in `notes.md`.

- DECISION: [default] Accept only the `!` form, not an `expect: <n>` note (the intent's open question). Going ahead with `!` alone unless told otherwise.
  - OPTION: `!` only — one form, which bash itself reads, and it covers every "nothing matches" check; a check needing one exact non-zero code can't say so
  - OPTION: `!` and `expect: <n>` — handles a specific exit code; adds a second syntax to parse and explain, which can drift from what actually ran
  - WHY: the bug's case, and every absence check by `grep` or `git grep`, is any non-zero exit, which `!` states exactly

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_loop.py
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_loop.py
