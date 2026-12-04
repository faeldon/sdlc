VERDICT: PASS

The factory README and the three agent docs now match the diff. The builder, resolver and behaviour-reviewer agent docs now say how to cite a multi-line command. The README now describes pipefail, latest-run judging and multi-line citations. I checked the README's pipefail claim against `_pipefail()` in `factory.py`, and it holds. None of the four context docs I read (AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md) says anything about how evidence citations are judged, so none went stale. AGENTS.md's evidence passage (`evidence_problems()`, `session_calls()`, `read_evidence()`) is still true.

## Notes
- NIT: plugins/factory/agents/reviewer-behaviour.md:98-99: the new sentence was spliced in mid-paragraph, leaving one line far over the wrap width. Re-wrap it. {docs S low}
- Done well: the README states the pipefail and latest-run rules once, where the existing evidence rules already sit, and the three agents get the same short instruction on citing multi-line commands.
- Read: the four docs named in the prompt, `git diff` and `git status` for the change, the change's `intent.md`, the factory README's evidence section, and the three agent diffs. I grepped `factory.py` for `pipefail`. I did not read `spec.md` or `plan.md`. I ran no gate or tests.
