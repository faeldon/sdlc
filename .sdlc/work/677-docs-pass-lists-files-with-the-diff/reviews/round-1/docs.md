VERDICT: PASS

The diff only reorders checks inside `_docs_applies()`. It also takes the untracked files from the diff reading that `_passes_report()` already makes. Nothing the docs describe changes: no command, flag, key, path or default, and the report's keys and wording are the same. I found no doc that names `_docs_applies` or the docs pass's file listing. The two `ls-files` mentions in `docs/REFERENCE.md` (lines 138 and 834) are about other things: the cases `scope` run and the round gate.

## Notes
- The change adds nothing a reader would need to find in a doc. The new rule that only (b) needs the files list is in the function's docstring, which is where it belongs.
- Done well: the docstring says why (b) is tried last and that untracked paths are never listed twice.
- I read `AGENTS.md`, `docs/REFERENCE.md` and `intent.md`, then the diff of `scripts/sdlc.py`. I grepped all four listed docs for `_docs_applies` and `ls-files`.
- I did not read `README.md` or `docs/CONTRIBUTING.md` in full. The grep found nothing in them about this.
