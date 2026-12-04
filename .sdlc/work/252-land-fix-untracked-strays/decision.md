DECISION: READY

**Why:** All five reviewers returned PASS and the gate is green (`./check.sh`, exit 0). `cmd_land_fix()` now amends only tracked paths and untracked paths that were absent at `--ask`. It refuses any other untracked path before amending, and names each one. One test covers a listed stray being refused, a missing list being refused, and the builder's new file being amended once the stray is removed. Nothing in the reviews suggests the intent was wrong.

**Open items:** None. The NITs are minor:
- code reviewer: a file listed at `--ask` that the builder then edits in place is refused as a stray. This is the safe direction and is undocumented.
- test reviewer: the `git status couldn't be read` refusal has no test.
- security reviewer: the list is newline-separated, so a path containing a newline escapes the stray check.

**Decisions to confirm:** There is no `decisions.md`, so there are no open defaults or blocking decisions.

**For the person at ship:**
- Look first at `cmd_land_fix()` in `plugins/factory/scripts/landing.py`: the new refusal, written in the same terms as `UNSNAPPED`.
- Look at `build/land-<k>.untracked`, which is written once at `--ask`.
- `landing.py` may be a `[review] sensitive` path. That is an inference from the AGENTS.md note on why `landing.py` is a separate module; I did not check the config.
- The change touches no published interface.

- IMPACT: patch — a stray untracked file no longer gets amended into a landing commit; the step refuses and names it instead.

**Undone items:**
- UNDONE: `build/land-<k>.untracked` sits in the change's folder, where the builder could edit it during its round, and the records ledger doesn't vouch for it. It guards against an accidental stray (a gate run's leftover), not a builder that rewrites the list. Vouching it (`RECORD_GLOBS`) would close that, if it's ever worth it. → seed: Vouch land-fix's untracked list in the records ledger
- UNDONE: `_ship_args()` builds the same "untracked outside the folder and `STATE_FILES`" list inline; it could call `_untracked_outside()`. Left alone: out of this change's scope, and 250 is editing nearby. → seed: Have `_ship_args()` call `_untracked_outside()`
