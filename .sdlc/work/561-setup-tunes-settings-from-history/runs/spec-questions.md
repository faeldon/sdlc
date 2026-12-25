
**Resolved**

- **Does the one yes also file the seeds?** I drafted yes, as two commits. `/sdlc:idea` can't be started by a model, so the other way costs you a command and a question per seed. The order is the reverse of the intent's wording, seeds first, because `inbox-commit` refuses while a config edit is uncommitted. This widens what setup's yes approves, so say if you'd rather hand the seeds to `/sdlc:idea`.
- **Which figures are in the first version?** The Design's table: everything the notes list that a committed record holds, plus the hand gate's seconds. The factory's own settings wait for 2026-12-24-30.
- **What window?** The last 30 closed changes, not since the last retrospective, which could be a day ago and hold one change.

**Left for you**

- **Should `retro` or `status` nudge, and at what line?** I left it out. The notes describe a one-line nudge, but the intent leaves it open, and with no `tune` run yet any threshold is a guess. Adding it now means picking a number, such as gates waiting past an hour. Leaving it means `tune` runs only when someone thinks of it.
- **Allowlisting `tune`.** The intent asks for it, so it is in. Each host's next `/sdlc:setup` will then find one rule missing and propose a settings edit.

**Where the notes or intent and the code disagree**

- **Measured fit.** Both name the machine history. It is the factory's file, and a test forbids core to name it. `tune` prints cores used against the share given, from committed records.
- **`[machine] slots`** is a factory setting, not one of `CONFIG_KEYS`, so `tune` doesn't show it.
- **Slowest tests.** The intent has `tune` read them from the last retrospective's report, but reports never hold them, so they are always unmeasured in this version.
- **`CONFIG_KEYS`' descriptions.** The intent lists them as affected. They are code comments, and the reference already describes each key, so I add none.
- **Plugin gaps.** The notes also allow a seed in the plugin's own repo. Setup only prints the `/sdlc:bug` line.

**Worth knowing before you approve**

- With no `[review] sensitive` paths, every factory run reviews at full depth. Adding a first path lets all the others review light, so `tune` notes it.

**Nits**

- Left 2026-12-24-26 (nothing guards the reason `*` is named only with a box). It is cost S, but this design doesn't edit `tests/test_pull_request.py` and its theme is `tests`. None taken.

The notes name no image or file, so nothing is unread.
