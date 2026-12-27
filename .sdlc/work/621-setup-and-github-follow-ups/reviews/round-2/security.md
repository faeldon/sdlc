VERDICT: PASS

## Notes

This round turned up no Critical, High or Medium findings. I reviewed the five reworked paths and checked the two changes the arbiter kept and the nit I handed the builder last round. All three were made, so I raise none of them again.

**What I checked against round 1:**
- **The nit I handed over (`scripts/register_github.py:1187`): fixed.** `post_verdict()`'s `there()` now normalises whitespace the same way on both sides, using `words(...)` on this run's `why` and on the newest posted one. A `why` with doubled spaces or tabs inside a line now matches its own posted comment, so a rerun after a stopped run won't post the verdict twice. The check also still compares only against the newest verdict that `verdicts()` keeps, and that function counts only comments from members (`TRUSTED`). So someone outside the repo still can't post a matching comment and stop a real verdict from going up.
- **The kept code change (`scripts/sdlc.py`, `cmd_readiness()`): made.** `git.base` is now `missing` and `required` only when `not cfg["git"]["base"]`, which covers the `unset` and `refused` cases. A base that is set but has no branch in this clone shows as `ok`, with the refusal text as its detail, and stops nothing. A directory that isn't a git repo shows `n/a`. The tests cover the refused case and the no-main case.
- **The kept docs change (`docs/CONTRIBUTING.md`): made.** The `land_facts` bullet is re-wrapped within the file's 100-column width. "A `base` the host doesn't have yet…" now starts its own line, and `pr-check --setup` is no longer split across two lines.

**Trust boundaries, looked at again for the rework:**
- **Who can mark notes as already posted: no new exposure.** The new `_notes_posted()` reads issue comments from every open issue that holds an entry, and counts a comment only if a member wrote it (`association in TRUSTED`). So someone who isn't a member can't stop notes being posted by planting a comment with the right marker and text. It reads `c["body"]` only after the filter has confirmed the body is a non-empty string, so a comment with no body can't crash it. As decided under D1, an older identical comment counts as landed, and that has no security cost because only members' comments count.
- **Config text shown by readiness: same exposure as before.** The detail of the `git.base` item can carry text from the host's own `[git] base`, through `trunk_refusal()`. That is the same text `config` already shows. Readiness writes nothing, and setup changes the line only after the person approves it. `trunk_refusal()` still guards every git call that writes.
- **Reading commit pages from GitHub: unchanged since round 1.** The rework didn't touch `scripts/trackers/github.py`, where the reads stop after at most `LAND_PAGES` (10) GET requests.
- **Secrets, dependencies, destructive operations:** the rework adds none.

**What I ran:** `git status`, `git diff` on the reworked paths, and a read of `cmd_readiness()` around the change. I also read `decisions.md`, last round's `security.md`, and the gate record `build/round-2.gate.md`, which is PASS, round scope. I didn't run the gate or any tests.
