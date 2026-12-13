DECISION: ESCALATE

**Why**

All ten requirements are built and tested by the reviewers' account, every round 2 review is `VERDICT: PASS`, and the round-scope gate is green. The only thing holding it is D1, which the spec's *Contracts touched* explicitly leaves to the person.

**Open items**

None. All three kept CHANGEs from round 1 (CRLF comparison from the code reviewer, and the R2 and R6 tests from the test reviewer) are done and re-reviewed. What remains is nits recorded in `findings.md` (F2, F3, F6–F10), and there is no `notes.md`.

**Decisions to confirm**

- ESCALATED: D1: how long core keeps telling hosts about a retired key is a deprecation-policy call, and the spec says which release drops the note "is left for the person". `.sdlc/deprecations.toml` treats a `RETIRED_KEYS` entry as a shim removed on a set release, while the spec calls this similar `FACTORY_KEYS` entry a note and not a shim. The default (keep it until someone removes it by hand) changes nothing in what this change does today.

**For the person at ship**

- **Read first:** `_factory_drift()` and `_factory_removed()` in `scripts/sdlc.py`. They decide when setup offers to remove a line from a host's `factory.toml`, and when that removal is included in setup's commit.
- **Published interfaces, approved in the spec:**
  - `drift` gains `factory` entries and a `deprecated` class (R2, R3). While one is pending, `readiness`'s `complete` is false.
  - Setup's existing question now also covers removing the key's line (R8, *Contracts touched*).
  - The factory's `gate_jobs` warning now names the file, line and release (R9).
- **Your step at the landing (spec, Verification):** run `/sdlc:setup` in a scratch host with `gate_jobs = 3` in `.sdlc/factory.toml` on `main`. Check that the Step 4 dialog shows the one-line diff, and that after yes only that line is gone. It does not stand in for a test the repo could run without a person or a paid model call.
- **For the 1.16.0 release:** `test_factory_keys_match_the_factorys` looks up the `gate-jobs` shim by name. Removing that shim will mean editing this test too, even though the `FACTORY_KEYS` entry stays.
- **Gate scope:** the recorded gates ran `./round-check.sh` (round scope), not the full `./check.sh`.

**Release impact**

- IMPACT: minor — setup can now find and remove a deprecated or retired key in a host's `factory.toml`, and nothing a host already does has to change.
