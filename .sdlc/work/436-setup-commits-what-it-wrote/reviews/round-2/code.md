Both nits are still true.

VERDICT: PASS

Both kept docs changes are done. In `docs/REFERENCE.md`, the `setup-commit` sentences now sit in their own paragraph after the `.sdlc/setup.json` one, so "It holds…" refers to the record again. `AGENTS.md`'s *Setup: `drift()` and `readiness`* paragraph now covers `setup-commit`: its one commit on the base branch, the literal pathspec, the `setup_writable()` limit, the subject, that it never pushes, and that `--check` writes nothing. I didn't re-review code or tests from round 1, since the rework only touched these two docs.

## Notes
- NIT: scripts/sdlc.py:11852: `--check` re-reads each untracked file with `read_text`. A large untracked file, a generated doc for example, would put its whole text into the JSON and the question's preview. Cap the text, or name the path only. {robustness S low}
  - The line is now at 11837, but the finding is unchanged.
- NIT: scripts/sdlc.py:7856: the `SETUP_SUBJECTS` comment now wraps awkwardly ("A" alone at the line end). Rewrap it. {style S low}
  - The wrap is now at lines 7857–7858 ("as its skill words it. A" ends the line before "subject…").
- NIT: docs/REFERENCE.md:538-541: step 5 now reads as one run-on sentence. It says a refused commit "prints the line instead," then gives the `git add … && git commit` command, then says "from `readiness`'s `uncommitted`." Split the sentence so the command and its source are clear. {docs S low}
- Done well: the `setup-commit` paragraph in REFERENCE.md lists every refusal case. It also separates `--check` (writes nothing) from the commit itself.
- Run: `git diff` on `AGENTS.md` and `docs/REFERENCE.md`, plus reads of the two nit sites in `scripts/sdlc.py`. I ran no tests or gate commands.
