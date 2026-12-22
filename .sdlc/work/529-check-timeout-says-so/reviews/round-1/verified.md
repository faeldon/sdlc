- KEPT: test: C1: .sdlc/work/529-check-timeout-says-so/checks.md: in *The skills name a timeout*, the greps for `timed out and at what limit` and `Timed out: <name>` need a phrase to stay on one line, so a rewrap would fail them; grep a short token, or join lines and squeeze spaces first

## Notes

- **Why it's kept:** `templates/checks.md` says a check that pins prose "greps a short token, or joins lines first … so a rewrap can't fail it". Both greps break that rule. The check should pass today, since both phrases are on one line (`plugins/factory/skills/build/SKILL.md:695`, `plugins/factory/README.md:1137`). The defect is that a rewrap could fail it while the text is still there.
- **Untouched list:** the script lists C1 as untouched, but `git status` shows the change folder, `checks.md` included, as new and untracked. This change wrote the file, so the problem isn't pre-existing.
- **What I ran:** `git status`, greps of the two phrases and of the rewrap guidance, and reads of the change folder, the test review and the build skill around line 695. I ran no tests and none of the `checks.md` commands. One earlier command didn't run because the machine's slots stayed short, and I reran the greps afterwards.
- **A nit I didn't weigh:** the test reviewer also noted that R11's "a real failure keeps today's sentence word for word" isn't fully pinned at `tests/test_train.py:1469`. It wasn't one of the round's changes.
