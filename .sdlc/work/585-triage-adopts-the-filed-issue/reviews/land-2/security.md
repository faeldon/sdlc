VERDICT: PASS

## Notes

**This round only resolved a conflict in tests.** The rebase onto `568d2257` had one conflict, in `tests/test_land.py`. Both sides had added tests at the end of the file, and `land-1.md` and `land-2.md` say both sets were kept and no test line was changed. I checked the base commits since this change's earlier rounds (600, 601, 605 and 606, with their `Close` commits). None of them touch `scripts/register_github.py`, `scripts/trackers/github.py`, `landing.py` or `autopilot.py`. `_Run.once(self, key, call)` is still the two-argument form that the patch-2 fix was written against. So the security-relevant code is what round 3 and patch 2 passed, and D5 and D6 are present in it:
- **D5:** `record_filed_issue()` also records the number on `NOT_OPEN_UNREAD`.
- **D6:** `view()` takes no seed from a planted body marker while an `adopt:<id>:<N>` key waits for its entry (`adopting()`).

**Trust boundaries in the whole diff, checked with STRIDE:**
- **The filer's issue body and comments (untrusted).**
  - A seed's id comes only from a member's entry comment (`TRUSTED`). The body decides nothing on an adopted issue.
  - `adopt()` writes the change marker and `FILED_MARK` above the filer's text, and `_kept()` takes the first match. A mark the filer plants below them changes nothing.
  - If the filer plants `FILED_MARK` on an issue that was never adopted, `filed_by_someone()` only adds the landing's `issue` signal. That fails safe.
  - Bodies go to `gh` as stdin through `--body-file -`, with no shell, so nothing can be injected.
- **The filer edits the adopted issue after a change takes it.** They could delete the change's `<!-- sdlc:<slug> -->` line, or the mark line. `_change_issue()` would then stop finding the issue, or `sync` would rewrite the body whole. The only issue harmed is the filer's own, and GitHub's edit history keeps every version. The spec names this. Someone outside the repo can't add the `sdlc` or kind labels, so they can't make an issue look like a change or a seed, and `_dependency()` still requires the label.
- **The landing's signal.** `land_signals()` adds `issue` for `filed` and for `filed_unread`. The records ledger keeps the issue number: it is written at `open-seed`, autopilot's `open_seed`, `start` or the first `agent`, before any agent runs, and from the main checkout's `sdlc.py`. So neither the filer nor a branch edit can make the landing approve itself.
- **Secrets and public text.** I scanned the diff for tokens, home paths and agent attribution. The only hit is a quoted `/Users/<name>/...` placeholder in an evidence file. Every new comment and body part is fixed text with ids and numbers filled in.

**Low (robustness, not exploitable):** `_kept()` matches the first line in the issue body that is exactly `<!-- sdlc:filed -->`. If a change's rendered body ever held that line on its own (say, quoted in an intent's code fence), the next `sync` would treat the text from there on as the filer's and add it again below the rendered body. That would grow the body on each sync, and skip the retitle on an issue that was never adopted. No outsider controls the rendered body, so this is not a security finding.
- NIT: scripts/trackers/github.py:1307: `_kept()` takes the first `keep_from` line, which can sit in the change's own rendered part; matching the first one after the `<!-- sdlc:<slug> -->` line would make the split independent of what the intent quotes {robustness S low}

**What's done well:** every uncertain reading leans towards needing a person (`filed_unread`, the ledger record at `start`). Adoption labels the issue before posting the entry, so a stopped run's state can be seen and finished. The filer's text is never edited and is given back on a drop.

**What I checked:**
- **Read:** the intent, the spec, `decisions.md` (D1–D6 are settled), `land-1.md`, `land-2.md`, the round-3 and patch-2 security reviews, and the code diff against `568d2257` (`register_github.py`, `trackers/github.py`, `sdlc.py`, `factory.py`, `landing.py`, `autopilot.py`, and the skill and doc wording).
- **Ran (read-only):** `git log` on the touched files over the new base, a check of the current `once()`, a grep of the cross-references, and a secret and attribution scan of the diff.
- **Not run:** the gate and the tests. My verdict rests on reading the code and on the earlier rounds, which these files haven't changed since.
