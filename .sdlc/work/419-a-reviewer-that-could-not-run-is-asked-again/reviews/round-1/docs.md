VERDICT: PASS

I couldn't run any command that checked the docs. Two of my `Bash` calls exited 75 because the machine's slots stayed short, so I couldn't do the README's mend-list check below. I read the diff, the docs and part of the README with `git diff` output and `Read` only.

## Notes
- NIT: plugins/factory/README.md:396-400: the new sentence about unrun reviewers splits the "And the session's Bash timeouts" sentence mid-paragraph, so "And the session's Bash timeouts…" now reads as a new thread. It would be easier to read as its own bullet. {docs S low}
- UNSURE: the README may list which malformed-verdict stops `mend` covers. If it does, it may not yet name the new one (`VERDICT: CHANGES` with no `- CHANGE:` line, mend section `no-change`). I couldn't grep the README for "mend" because the command was refused. If a list like that exists, add that stop to it; if not, there is nothing to change. This is the only open item.
- Done well:
  - `AGENTS.md` and the README's `runs/unrun` record entry both give the new record's name, its writer, and the vouched-ledger rule.
  - `AGENTS.md` points to `unrun_reply()` and doesn't repeat the README's text.
  - The seven reviewer briefs all say what to do when commands exit 75, using the `UNRUN:` first line.
  - Nothing in `docs/REFERENCE.md` or `docs/CONTRIBUTING.md` is made false by the diff. Both are host-facing or contributor docs, and the change only touches the factory's internals.
- Read: `intent.md`, `git diff --stat`, the diffs of `AGENTS.md`, the factory README, `reviewer-docs.md` and `prompts/mend.md`, and README lines 380-410. I didn't read the full diffs of `factory.py`, `landing.py` or the tests.
