VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:553: "That is a config key a release retired …, a template override …, or a project or product doc it can't parse" reads as the whole of `breaking`, though a retired factory key now lands there too. The paragraph at line 563 says so, so adding "or a factory key the plugin no longer reads (below)" would make the list complete. {docs S low}
- NIT: AGENTS.md:244: "`RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the same change" could add that a dropped `factory.toml` key goes in `FACTORY_KEYS`. `tests/test_machine.py` and the comments on both lists already enforce and explain it. {docs S low}

**Done well**
- The new `docs/REFERENCE.md` paragraph (*A factory key on its way out*) matches the code I compared it with. That covers the base-branch-only read, `deprecated` against `breaking` by `until`, `proposed` only on the base branch's checkout, and the exact-removal rule for `uncommitted`.
- `AGENTS.md`'s list of what core reads from the factory's files now includes this read and names its pinned copies.
- `plugins/factory/README.md`'s `gate_jobs` comment now gives the release that stops reading it and says what setup does.

**What I read**
- **Change folder:** `intent.md`, `spec.md`, `plan.md`, `decisions.md`, the round 1 builder report and the gate record (PASS, round scope).
- **Diff:** all of `git diff`.
- **Docs:** `AGENTS.md` (from the session context and by search), and the relevant parts of `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and `README.md`, found by searching for `gate_jobs`, `factory.toml`, drift, setup and `uncommitted`. I didn't read those three end to end.
- **Also checked:** `plugins/factory/README.md`'s `gate_jobs` lines, `.sdlc/deprecations.toml`, `drift_pending()` in `scripts/sdlc.py` and `_machine()` in `factory.py`.
- **Commands:** only `git status`, `git diff`, `ls`, `cat`, `rg` and `sed -n`. I ran no tests and no `drift`.

The builder's open default D1 (when core drops `FACTORY_KEYS["gate_jobs"]`) is already recorded, and no doc I checked says otherwise, so I raise no new decision.
