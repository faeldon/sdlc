
**I resolved these from the code:**

- *Which settings have figures today?* The panel (`reviewers`, `light.reviewers`), `rounds` and `light.rounds`, each role's model and effort, `machine.slots`, `land.batch`, `land.moves` and `autopilot.debt` (Design, *Which figures each key gets*). Every other key shows `[]` until a record holds something for it. `max_runs` is worked out from other settings, not set (`max_runs()`), so it is printed but isn't a key. The light depth's threshold is `[review] sensitive`, a core key `sdlc.py tune` already covers.
- *The core's figures through copies of its parsing* (the intent's Outcome 3): nothing needs copying. `round_check` and `land_rest` are `sdlc.py tune`'s, and every factory figure comes through `scripts/run_records.py`, which `factory.py` already loads (`_load_run_records()`). The intent's Affected names `plugins/factory/scripts/run_records.py`; it is core's `scripts/run_records.py`, and the figures go in a new `plugins/factory/scripts/tuning.py`.
- *What counts as "too few to act on"?* The script marks a figure over fewer than 5 changes `few` (`TUNE_FEW`, the count measured fit needs). The skill proposes nothing from one. A different threshold is a one-constant change, if you'd rather.

**These are yours to decide:**

- **The contract change (flagged in *Contracts touched*).** Should the factory commit the approved edit through `sdlc.py setup-commit` (`tune --commit`)? Yes means AGENTS.md's "`landing.py` is the one place it commits" gains `tune --commit`, and the edit takes effect at once. No means the skill writes the file and prints the commit for you to run. Until you commit it, the edit does nothing (runs read the base branch's committed file), and the dirty main checkout blocks `release` and `inbox-commit`.
- **The commit's subject.** Reusing `setup-commit` means `Refresh the sdlc setup for <version>`, the same subject `/sdlc:setup tune`'s edits land under. A subject of its own (`Tune the factory's settings`) needs a flag on `setup-commit`, which is a core change.
- **Seeds: filed behind the yes, or printed?** This spec prints `/sdlc:idea …` lines for you to type, as the factory's `eval` and `review` hand you `/sdlc:bug` lines. Filing them behind the one yes, as `/sdlc:setup tune` does, saves those stops, at the cost of two more pass-throughs and setup's seeds-first ordering.
- **The pull-request path.** With `[git] land = "pr"`, `tune --commit` proposes through setup's own pull request, and `/sdlc:setup` brings it in once merged. That needs a side file (`pr.md`) restating part of setup's `pull-request.md` for the factory's skill. The other choice is to refuse in that mode for now.
- **Should `/sdlc:setup tune` point to `/sdlc-factory:tune` when the factory is enabled?** Not in this spec: setup's `tune.md` keeps "Never edit `.sdlc/factory.toml`". Adding a one-line pointer there costs core skill tokens (O7) for every host, and helps only hosts with the factory.
- **Should the retrospective name factory settings worth tuning?** Not in this spec. The retrospective already reports the figures (spend by role, machine waits, depth). Having it point at `/sdlc-factory:tune` would be a retro change of its own.

**Nits and design notes:** no nits were offered and none was taken in, so the Requirements have no `Nits taken in:` line. No design notes were named.
