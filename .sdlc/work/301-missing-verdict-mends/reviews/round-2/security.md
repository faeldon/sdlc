VERDICT: PASS

## Notes

**Trust boundary.** The one untrusted input this change touches is what a model writes: a reviewer's `reviews/round-N/<role>.md` or `reviews/land-N/<role>.md`, and the approver's `decision.md`. Until now, a reply with no `VERDICT:` or `DECISION:` line that the script could read stopped the run with `rerun`. This change sends it to the existing mend, then reask, then hand ladder instead.

STRIDE, for what that input can reach:
- **Tampering / Elevation:** A reviewer that never gives a verdict can't use this to get past review. The ladder is bounded: one mend per role per round and one reask, and the reask runs only after the person's yes. After that the change is shipped by hand. `opening()`, which decides whether a reply counts as an answer, is unchanged, so a reply with no verdict is never read as PASS. In `land_verdict`, `replied` holds only when every problem is a mendable reply. A red gate or check, a record the ledger doesn't vouch for (`vouched()`), and an agent's edit of `decisions.md` or `spec.md` (`edit_problems()`) all still stop the landing and are never mended.
- **Injection:** The mend's words come from fixed `prompts/mend.md` sections (`no-verdict`, `no-decision`) with no placeholders, which `PROMPT_PARTS` pins with empty fields. Nothing from the reply is put into a prompt, shell or path. The file paths are built from the round number and the role name in `REVIEWERS`, as before.
- **Denial of service / recursion:** Mends and reasks are counted in `runs/mended`, through `land_mended()`/`land_reasked()` for a landing, so a role that keeps replying without a verdict can't loop.
- **Info disclosure / spoofing:** Nothing here is affected. No logs, no secrets, and no new dependencies.

**Agent features.** Resuming a reviewer's own session for a landing mend (`cmd_agent`'s `resumed` now uses `verdict_unread(target)`) gives that session no new tools or permissions. The disagreeing-lines case already worked this way, and autopilot's limits are unchanged.

**D1 (decided: add it here)** extended the fix to `landing.py`, which is a sensitive path. I read the whole of `land_verdict`'s decision tree (lines 3770–3870): only reply problems that can be mended join the ladder, and every other stop keeps its way.

**What I checked:** the full uncommitted diff, `intent.md`, `decisions.md`, `build/round-2.gate.md` (GATE: PASS, `./check.sh`, exit 0), and `opening()`, `preamble()` and `_disagrees()` in `factory.py`. I ran no tests, since the gate is the script's job.

- NIT: plugins/factory/scripts/factory.py:2055: `unanswered()` reads a whole reply with `read_text(encoding="utf-8")` and no `errors=`. A reply with bytes that aren't UTF-8 would raise instead of being mended or stopped. `_disagrees()` already behaves the same way, so this adds no new exposure {robustness S low}
