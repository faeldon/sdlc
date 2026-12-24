VERDICT: PASS

## Notes

- **No doc is made false:**
  - `plugins/factory/README.md:726-729` now names both new rules: the lines after a cited heredoc, and a failed call's move into a scratch directory.
  - Its pointer to `evidence.py`'s docstring holds, since the module docstring says both (the "A move into a scratch directory (544)" and "Lines after a heredoc (544 R1)" paragraphs).
  - The agent prompts' "a heredoc as it ran, every line of it" (`builder.md:337`, `resolver.md:80`, `reviewer-behaviour.md:146`) stays true.
- **Nothing to add to the other docs:** searching `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` showed no description of either rule. The `## Evidence` section at `docs/REFERENCE.md:1624-1628` is ship's own findings file, which this diff doesn't touch.
- **The gap I noted in round 1 is closed:** R1's heredoc fix is now in the diff, and the README and the docstrings of `cited_commands()` and `_cited()` describe it. Its tests are in `tests/test_evidence_record.py`, as the kept change asked.
- **Done well:** the docstrings say what happens both ways, when the trailing lines are part of the command and when they are pasted output. They also state that a citation no call ran is still refused.
- **Read:** `intent.md`, `decisions.md`, my round 1 review and the diff of the four reworked paths. I ran `git status`, `git diff`, `cat`, `ls`, `grep` and `sed -n` over the four named docs, `plugins/factory/` and `evidence.py`. I searched the named docs rather than reading each in full. I ran no tests or gate.
