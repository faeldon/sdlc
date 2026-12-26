I rewrote the Evidence paragraph in `builder.md` and `resolver.md`, updated the test that pins it, and the full gate passed. The change is uncommitted, and I made no `plan.md`: this is a Tier 1 change touching three files with one edit each.

**What changed.** The paragraph still asks for each command to be cited as `$ <command>` with a green run. It still says the record keeps each command's exit and the last 20 lines of its output, and keeps the sentence on citing a check negated. The "adds nothing to your evidence" clause is gone. In its place:

> Pipe what you like while you work, but cite a command only if its last run was unpiped and not before a `;`: behind a pipe the exit is the last stage's, and before a `;` it can't be read. Before citing one whose last run was piped, run it again unpiped and cite that run.

I followed the intent's recommendation on its open question: the paragraph no longer mentions `set -o pipefail`. The refusal message in `evidence.py` still names it, and I left `evidence.py`, the mend prompt and the behaviour reviewer's prompt alone.

**The test.** `CITES_GREEN` in `tests/test_evidence_record.py` now holds the new paragraph, and `test_the_evidence_prompts_ask_for_citations` checks it is in both prompts. The check that it names `EVIDENCE_TAIL` (the 20 lines) is unchanged. I added a line for this change (582) to the test's docstring. I also changed "told no more of how to run or word one" to "how to word one", since the prompts now do say how to run a command.

**Prove it can fail.**
- With the new `CITES_GREEN` and `builder.md` not yet edited, the test went red on `AssertionError: builder.md`.
- After both prompts were edited, I deleted the word "unpiped" from the rerun sentence in `resolver.md`. The test went red on `AssertionError: resolver.md`. I put the word back and it was green again.

**Tests run.**
- `test_the_evidence_prompts_ask_for_citations`: 1 passed.
- All of `tests/test_evidence_record.py`: 118 passed.
- The full gate through `factory.py check 582`: it ran on the remote gate (run 51875378622) and passed, and plugin validation passed for both manifests. No file was edited after it.

**Docs.** The old sentence appears nowhere else in the docs. `plugins/factory/README.md` (line 821) points to `evidence.py`'s docstring for the citation rules. Those rules haven't changed, so it needs no edit.

Nothing went into `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
$ uv run --group dev pytest -q tests/test_evidence_record.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 582
```
