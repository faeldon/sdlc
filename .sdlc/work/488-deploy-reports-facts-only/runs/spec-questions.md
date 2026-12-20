
Resolved from the code:
- Where the lock lives, and whether `_main_lock()` serves: one lock per deploy, `sdlc-deploy.<NNN-slug>.lock` in the git common dir. `_main_lock()` doesn't serve. `_run_close_steps()` lets it go once the folder is removed, before the push and the deploy (`scripts/closing.py`, the `hold.close()` after `remove folder`). Holding it for up to `DEPLOY_TIMEOUT` would block claims, `inbox-commit` and every close.
- How the holder is known: by holding the OS lock (`_try_lock`), the way the factory's busy locks and the train's run lock are read (`_ticket_alive()`, `train_run_held()`). No pid is stored.
- How many lines, and whether both streams are kept: the record already keeps 20 non-empty lines per stream, kept apart, each cut to 300 characters (`DEPLOY_TAIL`, `DEPLOY_LINE`, `_tail()`). The spec keeps both bounds, shows both streams in full on the board and in `status`, and uses `line` only for one-line places.
- Older records: they read as stopped (`owed`, `failed`) or as deploying-and-started (`pending`) through one shim, `older_deploy()`, listed in `.sdlc/deprecations.toml`. An older `pending` is never rerun.
- "Never run" on a refused push: stopped, with `exit: null`, the deploy `command` and `why: "the push was refused"`, and no tail.
- The factory's `deploys_of()` copy that the intent names doesn't exist. `deploys_of()` is core's alone, and the factory reads only close's JSON report, so no pinned copy changes.
- The intent's Affected leaves out `plugins/factory/scripts/autopilot.py` (`deploy_stop()`, `preview_question()`) and `plugins/factory/skills/autopilot/SKILL.md`, `skills/close/SKILL.md`, `docs/FEATURES.md`, `AGENTS.md` and `plugins/factory/README.md`. They all read or describe the old states, so the spec takes them in (R14, R17).
- A rerun used to deploy again after a close died mid-deploy, which contradicts "never retried". R6 closes that gap with `started`.

Left for the person:
- **The marker in `.sdlc/deprecations.toml`:** that file holds only `[[shim]]` entries naming code (`where`). The marker's removal leaves no code, so the spec lists the older-record reader there and records the marker's retirement through `impact: major` and REFERENCE.md's one sentence. If you want the marker named in the deprecations file itself, the shim's `name` could say so (for example `deploy-record-owed-failed-pending`).
- **`remove_in` for `older_deploy()`:** an entry only lasts until someone runs `deployed`. One release after the one that ships this (`3.1.0`, if this ships as the major it is) is enough. A later version costs only the shim's few lines.
- **`impact: major`:** retiring the marker is a removal a host could have relied on. `patch` would hide that from the release note, since no host is known to print it. The choice is settled at ship.
- **Where a running deploy appears in `status`:** under Landing, as specified. The alternative is a `■ Deploying` section of its own. It's easier to spot, but adds a heading that's almost always empty.
- **Nits:** none were offered for these paths, and none were taken in.
