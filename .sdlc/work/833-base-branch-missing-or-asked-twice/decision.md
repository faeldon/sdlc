DECISION: READY

**Why:** The change builds every outcome in the intent. `retro` no longer crashes without a base branch, worktrees of one repo share one base-branch answer, `_docs_lists_at()` reads the config first, and the board clears `_TRUNKS` on each reading. All five round-1 reviewers returned PASS with no CHANGE lines. The gate record is `GATE: PASS`. The behaviour reviewer reproduced the crash before the change and saw exit 0 after it. I didn't read `build/round-1.evidence.md` or the diff myself, so the builder's test claims rest on the reviewers' account. There are no open decisions, no `notes.md` and no undone items.

**Open items:** none.

**Decisions to confirm:** none. `decisions.md` doesn't exist.

- SHOWN: The behaviour reviewer didn't see the "null with its reason" workaround-count line in `retro --json` or `retro --report` output. Only the new `tests/test_retro.py` cases cover it, and they passed in the gate. — worth a glance so the person knows that output rests on the tests.
- SHOWN: The code reviewer didn't check `build/round-1.evidence.md` against the builder's Evidence section. — information only.

**For the person at ship:** Look first at `scripts/sdlc.py`: `_trunk_key()`, `_checkouts()` (which now records common dirs) and `_docs_lists_at()`. The `.git`-name check in `_trunk_key()` is what keeps submodules and bare repos from sharing an answer. Then read `_workarounds()` in `scripts/retro.py`, and `_copy_only()` in `scripts/board.py`. The intent lists no published contracts touched, so none need approval.

- IMPACT: patch — `retro` no longer crashes without a base branch and `preflight` starts fewer git processes. Nothing anyone receives has changed otherwise.
