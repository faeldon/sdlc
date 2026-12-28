DECISION: READY

**Why:** The change touches only `tests/test_train.py`. Every site that wrote `.sdlc/config.toml` whole now goes through the new `_config()` helper. Both reviewers passed it in round 1 and the gate record says PASS. The two places that need the full depth, `_build_repo` and the marshal-prompt test, say so in comments. `checks.md` holds a check that fails only if a hand-built config comes back. The change has no `notes.md`, no `decisions.md` and no open findings.

**Open items**
- None.

**Decisions to confirm**
- None.

**What the person should see at the landing**
- SHOWN: Four sites the intent didn't count (the hand-written-record test, the refused-push test, `_build_repo()` and the pull-request prerequisite test) also dropped the listing, and now use `_config()` too. — the change covers more than the intent's eleven sites.
- SHOWN: `_build_repo()` drops the light listing only when it's given its own sensitive list. The marshal-prompt test uses `light=False`. — these are the two places the suite now deliberately runs at the full depth.
- SHOWN: The code reviewer didn't confirm that `entries.md` retires nit 2026-12-28-35. The builder reports it holds `Retire 2026-12-28-35`. — a quick check at the landing.

**For the person at ship**
- Look first at `_config()` beside `_repo()` in `tests/test_train.py`. Then look at `test_a_config_written_whole_keeps_the_light_listing`.
- The change touches no published interface.

- IMPACT: none — it changes only test setup, so nothing anyone receives is different.

There are no unticked items in `notes.md` (the file doesn't exist), so there are no `- UNDONE:` lines. The prompt names no irreversible paths, so there are no `- RECOVER:` lines.
