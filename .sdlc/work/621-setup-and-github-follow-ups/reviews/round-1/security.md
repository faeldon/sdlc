VERDICT: PASS

## Notes

No Critical or High findings. Round 1, so I reviewed the whole change.

**Trust boundaries the diff touches**

- **GitHub API responses, the commits list in `_authors()`.** The new loop adds only an integer `page=` to a query whose `base` and `since` are already quoted with `quote(..., safe='')`. Only GETs are made, through `_read`. STRIDE:
  - Tampering, information disclosure and elevation: nothing new.
  - Denial of service: at most `LAND_PAGES` (10) reads, so the worst case is about 10 × `LAND_FACTS_TIMEOUT`. Setup can't hang without limit.
  - A forged or empty response either hits the `isinstance(rows, list)` refusal or ends the loop early on a short page. It can only skew the advice, which a person still answers behind setup's WAIT.
- **Issue comments in `post_verdict()` / `post_notes()`, which decide whether a post counts as sent.** Before, an outsider couldn't suppress a post. That still holds:
  - `verdicts()` and the new `_notes_posted()` both filter on `association in TRUSTED`, so a non-member's forged `<!-- sdlc:verdict -->` or notes-marked comment can't make `there()` true and block a real post.
  - The change makes `there()` stricter: it must match this exact verdict or text, where before any verdict or notes would do. So it is harder to suppress, not easier.
  - `_notes_posted()` scans every open holder, not only the entry's issue. It still counts only members' comments, so this isn't exploitable.
- **The `[git] base` config value, in `cmd_readiness()` and setup's Step 2.** The refusal reason (`_base_name_refusal`) may carry text from the host's own `config.toml` into readiness JSON and setup's prompt. `config` already showed that same text, so the attack surface is no bigger. The person's answer is written only behind setup's existing WAIT. `trunk_refusal()` still guards every write, so a value read as an option still can't reach a git call.
- **Secrets, dependencies, destructive operations:** none added. The test fixtures hold no credentials. The fake-`gh` change in `conftest.py` only slices the list by page.

**Low (not security, filed for correctness):**

- NIT: [correctness] scripts/register_github.py:1187: `this["why"]` collapses all whitespace (`" ".join(why.split())`), but `verdicts()` only strips each line and joins the lines with a space. Doubled spaces or tabs inside one line stay. A `why` with two spaces in a row would then never match its own posted comment, so after a stopped run the verdict is posted again, which the spec's "nothing is posted twice" rules out. Fix: normalise both sides the same way, e.g. compare `" ".join(x.split())` for both whys. {robustness S med}
- In `cmd_readiness()` the new `git.base` item is `required=True`. That is what the intent asks for ("`complete` errs towards false"), and it stops only skills that check readiness until setup fixes it. Noted, not a problem.

**What's done well:** member filtering stays at every point that decides whether something was posted. The paging has a fixed cap. The record is still written as `sending` before the post, so the *Intake* ordering holds. D1 (any matching notes comment counts as landed) has no security cost, because only members' comments count.

**What I checked:** I read `intent.md`, `decisions.md`, the gate record (`build/round-1.gate.md`: PASS, round scope) and the full uncommitted diff. Then I read the code it relies on: `_post_once`, `verdicts`, `_marked`/`view`, `TRUSTED`, `trunk_refusal`, `_resolve_trunk` and `cmd_readiness`. I grepped the test diff for credentials and found none. I ran no tests and didn't run the gate.
