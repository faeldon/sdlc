I built the change in one slice and the tests I ran pass. It is uncommitted, ready for `/sdlc:ship`.

The evidence was refused because I had only ever run the two named tests inside a longer call, after a `cd` and an edit script. The checker couldn't split that call, so it read the citation as never run. I've now run them on their own (2 passed). The other three citations ran after a `cd … &&` that exited 0, so the checker could read them.

**What changed:**
- **The two briefs** (`plugins/factory/agents/builder.md` and `resolver.md`): one new sentence in each `## Evidence` paragraph, right after 255's "a pipe's exit is its last stage's". It says: "Run each command you'll cite as its own call, or join them with `&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it ran."
- **The refusal** in `evidence_problems()` (`plugins/factory/scripts/factory.py`) now ends "run it on its own, or join it with `&&`". Only the wording changed; the rules for what passes didn't.
- **`plan.md`**: I wrote one because the change touches four files. The build follows it.

**Tests** (both in `tests/test_evidence_record.py`):
- `test_the_evidence_prompts_ask_for_citations` now fails if either brief stops saying "as its own call" or "join them with `&&`, never `;`".
- `test_a_cited_part_has_no_better_exit_than_the_call_s` now checks that the refusal's full text includes the `&&` way.
- Both failed first for the reason I expected (the sentence was missing, and the refusal had the old wording), then passed after the edits.

**Runs:**
- The two tests above by name: 2 failed before the edits, then 2 passed after, run on their own.
- `tests/test_evidence_record.py` and `tests/test_factory_depth.py`: 91 passed.
- `tests/test_skills.py` and `tests/test_defaults.py`: 633 passed.
- ruff check and format check on the two touched Python files: clean.

**`notes.md`**: one unticked line about the behaviour reviewer's brief (see the decision below).

**Something to know:** the new refusal also appears for a cited command that ran with `| tail` after it. There, joining with `&&` doesn't help, and only running it on its own does. I kept the wording the intent gave, since it states both fixes.

- DECISION: [default] Leave the behaviour reviewer's brief out of 259 and file its cited-but-never-run `cat` as its own bug. Going ahead with that unless told otherwise.
  - OPTION: file separately — 259 stays the narrow `;` fix it was opened for; the behaviour reviewer's problem is a different one (citing a file it read with Read, not a chained command), and nothing about chains fails it, since a part counts as run for that role whatever the exit.
  - OPTION: take it in here as a third brief — one change instead of two; but its sentence and test would be about something else (only cite a command run in a shell), which is beyond this intent's Outcome.
  - WHY: the intent's Outcome names only the builder and resolver briefs, and the behaviour reviewer's failure is a different one.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py
$ uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_defaults.py
