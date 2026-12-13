DECISION: READY

**Why**
The intent's Outcome is built: `_base()` now reads `[git] base` from the main checkout's config, keeping the `main` fallback and the `rev-parse` check. All three reviewers passed in round 1, and the new tests cover `_base_factory()`, `_review_list()` and the `[land] probe` refusal in `_land_readiness()`. The behaviour reviewer also reproduced the hole with the old script and saw it closed with the new one.

**Open items**
None: no reviewer raised a CHANGE.

**Decisions to confirm**
None: the change has no `decisions.md`.

**For the person at ship**
- Look first at `_base()` in `plugins/factory/scripts/factory.py`, then the two new tests in `tests/test_land.py`.
- The recorded gate is a round-scope `./round-check.sh` pass. The builder says the full check also passed, but I found no record of it, so the landing's gate is the one to rely on.
- Core's `sdlc.py context`, run directly without `--base`, still takes the base from the checkout it is given. Ship's `preflight` passes the main checkout's base, so ship is not affected.
- I saw no published interface change.

**Release impact**
- IMPACT: patch — a change's worktree can no longer pick which branch's factory policy applies, and nobody holding the previous release has to do anything differently.

**Undone items**
- UNDONE: A few core readers still take `[git] base` from the checkout they're given → dropped: its `cmd_context()` part is filed by the pre-existing item below, its claim that ship's doc list could shrink is wrong because `preflight` passes the main checkout's base, and the builder reports that `setup_uncommitted()` and `analyze()` read no policy table
- UNDONE: pre-existing: scripts/sdlc.py:12135: `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given. From a change's worktree, the change's own `[git] base` picks what the context-doc list is diffed against. I read this in the code and did not run it. → bug: low: scripts/sdlc.py: `sdlc.py context` run from a worktree takes its default base from that worktree's config
