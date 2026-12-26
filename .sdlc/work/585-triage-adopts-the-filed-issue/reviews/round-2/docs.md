VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1373-1376 (the `filed` sentence in *Issues people file*): It says `preflight` names `filed` "read from the member's entry, … never from the body its filer can edit". That is no longer true. `register_github.filed_by_someone()` reads the entry first, so a filer who edits the mark out of their body doesn't clear the signal. It also still returns true when the body holds `<!-- sdlc:filed -->`. Also, `_closes_report` can print `filed_unread` when the issue can't be read, and no doc mentions it. Edit: say the entry decides, the body's mark only adds to it, and `preflight` reports `filed_unread` with its reason when the issue can't be read.

## Notes
- NIT: docs/REFERENCE.md:1386: the `mark-triaged` sentence ("issue, or the change's issue), closing those a verdict closed. It reads only … a run") is 144 characters, past the wrap around it. Rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:1370: the `new --seed` line wraps unevenly (106 characters, with `new` and `--seed` split across lines). {docs S low}
- NIT: skills/triage/SKILL.md:~230: the `What it couldn't do it lists under failed: rerunning it` line runs past the wrap. {docs S low}
- NIT: plugins/factory/README.md:~456 and ~1653: the reworded `closes:` lines run long, as do the `closes:` lines in `skills/intent/SKILL.md` that this change edited. {docs S low}
- NIT: docs/REFERENCE.md:~1272: the register-table row now repeats the held-on-itself behaviour that the paragraph below says again. {docs S low}
- Done well:
  - Each new fact has one home, with the skills and the factory README pointing to it.
  - The factory README's note on the records ledger keeping the number is accurate.
  - The CONTRIBUTING tracker-interface entries (`issue()`, `mark(label=False)`, `keep_from`, `seed_body`) match the code.
- I read the diffs of the docs, skills and factory README, `intent.md`, the round-1 docs review, and the `filed_by_someone` and `_closes_report` code. I ran only `git`, `grep` and `awk`. I did not read the full text of `AGENTS.md`, `README.md` or `CONTRIBUTING.md` beyond the diff.
