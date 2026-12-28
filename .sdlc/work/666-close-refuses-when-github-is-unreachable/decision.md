DECISION: READY

**Why:** Every requirement (R1–R7) has a test, or a `checks.md` check for R7, that fails without the fix. The builder put the old condition back and watched each one fail. All five round-1 reviewers returned PASS with no Critical or High findings. The gate record is PASS (`./check.sh --round --remote`, exit 0). The change is a small subtraction in `_close_target()`. It refuses before anything is written, so a rerun resumes safely.

**Open items:** None. The five nits are filed `minor` in `findings.md` and none blocks the landing.

**Decisions to confirm:** None. There is no `decisions.md`, so no blocking decision and no open default.

**What the person should see at the landing**
- SHOWN: A host with `archive.target = "github"` whose close used to land unarchived when `gh` was missing now stops with an `archive:` refusal and lands once `gh` and a github.com remote are available. The spec states this as the intended behaviour change. It matters for a factory train, whose landing now stops at that change's close.
- SHOWN: `scripts/closing.py` is on the `[review] sensitive` list, so this was the heavier review. Security found no new untrusted input, and the target is still read from the main checkout's config, so a change can't turn the refusal off from its own branch.
- SHOWN: The tests hide `gh` by patching `shutil.which`, not by taking it off `PATH` as R1's check said. On Linux `gh` and `git` share `/usr/bin`, so removing that directory lost `git`. The builder also reworded the refusal ("a remote points at GitHub") so `test_core_never_calls_gh_itself` passes. Code and test reviewers accepted both.
- SHOWN: `plan.md` is an unfilled scaffold. That is allowed for a factory build, and the spec names the single branch to change.

**A check only the person runs**
- PERSON: In a scratch host with `archive.target = "github"`, run `/sdlc:close` from a shell whose `PATH` lacks `gh`. It should stop at Step 1 with the `archive:` refusal. Rerunning with `gh` back should land with `Closes #N`. The spec lists this as optional.

**For the person at ship**
- Look first at the `_close_target()` branch in `scripts/closing.py`, where `target in ("none", "github")` became `target == "none"` and `github` now gets its own refusal. Then look at the removed `c.unavailable` line in `_tracker_refusals()`.
- No published interface needs the person's approval. The spec says no config key or template heading changes meaning.

- IMPACT: patch — a host with a `github` archive target now stops cleanly where it used to land with its issue left open, and no key, template heading or interface changed meaning.

**Undone items:** `notes.md` doesn't exist, and the builder's report says nothing is left in it, so there are no `- UNDONE:` lines.
