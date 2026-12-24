R1 is built: a cited heredoc command that goes on after its `EOF` line now matches the one call that ran all of it, and is judged by that call's exit. 542's real `reviews/land-1/behaviour.md`, judged against its own record, now has no evidence problems under either the behaviour or builder rules. For that replay I stubbed the check that the script wrote the record.

Since the last reply I have only rerun the `git grep` you named, on its own. It took four tries because the machine's slots were short, and no code changed.

**The kept change (C1)**
- **What counts as the command:** the reader also takes the lines after the closing `EOF`, up to the next `$ ` line, fence or `## ` heading. They count only if the session ran exactly that. Otherwise they are pasted output, and the citation is read through `EOF` as before.
- **Refusals:** a citation that no call ran either way is still refused as never ran.
- **Copied replies:** `cited_commands()` still returns the text through `EOF`, so its caller in `factory.py`, which makes the copied-reply digest, works as it did. A session that ran the longer command no longer counts as having copied its reply.
- **Docs:** I updated the `cited_commands()` and module docstrings and the factory README's list of rules. The search below finds the places in `evidence.py`. It misses the README's entry, which now wraps across two lines.

**Tests**

R1 names `tests/test_evidence.py`, but that file tests this repo's retro evidence script. The new tests are in `tests/test_evidence_record.py`:
- `test_a_citation_going_on_after_its_heredoc_names_its_call`: 542's shape, its exit, and the refused cases.
- `test_output_pasted_under_a_heredoc_citation_breaks_nothing`
- `test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing`

The evidence and module tests pass, 311 in all.

**Proof the tests can fail**
- **Matching the call:** with the longer reading turned off, the first and third tests went red.
- **Pasted output:** with the lines after `EOF` always read as command, the second went red.
- **Refusing an unrun citation:** with one let through, the first went red on its never-ran assertion.

All the breaks are undone, and the test, lint and replay runs below are on the restored code. After them I only rewrapped one README paragraph.

**Known limit:** if a session ran the heredoc part but never the line cited after it, the citation still passes on the heredoc part alone, as it does today. The script can't tell that line from pasted output, and refusing it would break citations that match now.

There is still no `plan.md` (Tier 1) and no `notes.md`, and I raised no decisions.

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev python /tmp/replay542.py
$ git grep -n "the lines after a cited heredoc\|Multi-line citations\|cited_commands()" -- plugins/factory docs README.md AGENTS.md
```
