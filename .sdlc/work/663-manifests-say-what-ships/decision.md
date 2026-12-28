DECISION: READY

**Why:** Both manifest descriptions now match what ships. The sdlc one names `.sdlc/work/NNN-slug/`. The factory one lists the agents in `plugins/factory/agents/`, including the autopilot planner and intent-writer that the Approach left out. The retired-phrasing test now refuses "artifacts under work/", and the builder showed it go red when the pattern was removed. All five reviewers returned PASS. `build/round-1.gate.md` records `GATE: PASS`, and the builder reports `claude plugin validate --strict` passing on both plugins.

**Open items**
- None. The two nits, from code and docs, are about the factory description's length. Both are already dispositioned `minor` in `findings.md`.

**Decisions to confirm**
- None. There is no `decisions.md`, so there are no blocking decisions and no open defaults.

**What the person should see at the landing**
- SHOWN: The factory manifest's description (`plugins/factory/.claude-plugin/plugin.json:6`) is about 480 characters, in one sentence with a nested list. A marketplace card may truncate it, and the "Install it only where…" sentence is the part a person most needs. Both reviewers rated it a low-value nit.
- SHOWN: The builder added the autopilot planner and intent-writer to the factory description, which goes beyond the Approach. Both agents are in `agents/`, so leaving them out would have kept the description incomplete.

**For the person at ship**
- Start with the `description` fields in `.claude-plugin/plugin.json` and `plugins/factory/.claude-plugin/plugin.json`, then the new pattern and fixture line in `tests/test_feature_map.py`.
- No published interface changes. The manifest name stays `sdlc`, the license stays `MIT`, and there is no version bump.

- IMPACT: patch — the marketplace listing's text becomes accurate. Nothing anyone installs behaves differently.

**Undone items:** `notes.md` doesn't exist, so there are none.
