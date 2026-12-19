VERDICT: PASS

No doc now says something false after this diff, and I found nothing a reader needs that is missing. I read the diff and compared it with the docs but didn't run anything else.

- `docs/REFERENCE.md` (deploy section) matches `closing.py`:
  - **Steps:** Several `SDLC-OWED:` lines at the end of stdout read as steps in order, and one line reads as before.
  - **Failures:** A marker with other lines after it isn't one, and an empty marker is a failure.
  - **Record:** The record keeps `steps`, `line`, `deploy_command`, `exit` and a tail of 20 non-empty lines per stream, each cut to 300 characters. An old entry reads with its `command` as the one step.
  - **Way on:** The `/sdlc-factory:land` way on matches `deploy_line(train=True)`.
- `skills/close/SKILL.md` matches the report fields `deploy.steps`, `deploy.command`, `deploy.tail`, `deploy.line` and `deploy.exit`.
- `plugins/factory/README.md` and `plugins/factory/skills/land/SKILL.md` match `_deploy_stop()`, which lists each step in order.
- `docs/FEATURES.md` matches the new "last lines" wording.
- `AGENTS.md` matches the new read of `TRAIN_STATE` by `deploys_of()`. That key is also defined in `factory_records.py`.

## Notes
- NIT: `plugins/factory/README.md`:~199: the new line break leaves `sdlc.py` and `deployed <NNN>` split across two lines. Reflowing it would read better. {docs S low}
- Done well: `REFERENCE.md` states the exact rules (blank lines, a trailing non-marker line, an empty marker) and the host's "exit 77 means the rest is yours" case. The new `AGENTS.md` mention is a pointer, not a restatement.
- Docs read: `AGENTS.md`, `README.md` (no relevant change), `docs/CONTRIBUTING.md` (no deploy content touched), `docs/REFERENCE.md`, `docs/FEATURES.md`, the factory README, and the close and land skills.
- Commands run: `git status`, `git diff --stat`, `git diff` over the docs and scripts, and the head of `intent.md`.
- I didn't read `scripts/board.html` or the tests. The docs' account of the drawer and the "your steps" / "failed" / "pending" wording rests on the intent file, not on the HTML.
