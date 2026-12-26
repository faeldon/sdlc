VERDICT: PASS

## Notes

**Result:** patch round 1 makes the kept change (R1, `[x]` in `decisions.md`) correctly. It also closes the Low finding I raised in round 1 and its matching nit (F4). I have no Critical, High or Medium findings on this round's paths.

**The trust boundary this round touches:** comments on a closed `stage: dropped` issue reach `issue_drop()`. From there a drop's reason goes into the retro JSON, which the insight agents read.
- **Spoofing:** before this round, anyone who can comment could post a comment copying the `<!-- sdlc:<name>:intent.md -->` marker and have it read as the drop's reason. Now `issue_drop()` (`scripts/sdlc.py`, around line 9517) keeps a comment only when its `association` is in `register_github.TRUSTED` (`OWNER`, `MEMBER`, `COLLABORATOR`). That is the same rule `history_of()`, `_verdicts()` and `view()` already apply.
- **Failing closed:** a comment without an association is treated as untrusted. The tracker maps a missing `authorAssociation` to `"NONE"`, and `issue_drop()` tests whether the value is in the trusted list, so neither a missing nor an unexpected value passes. The only caller of `issue_drop()` is `retro._issue_drops()`, and it gets its comments only from `dropped_issues()`. No caller passes gh's raw shape, so no caller silently loses every comment.
- **Information disclosure:** `dropped_issues()` now hands each comment over as `{association, body}` only. The login and timestamp are gone before the data reaches core, as `_holder()` already does. That narrows what can reach a report.
- `register_github` is bound as a module global (`scripts/sdlc.py:11370`), so the name resolves when `issue_drop()` runs. `DROPPED_FIELDS` already asks gh for `comments`, and gh's comment objects include `authorAssociation`. Only `scripts/trackers/github.py` implements `dropped_issues()`.

**Not changed by this round (I noted both as Info in round 1):**
- An issue's body is still read as the drop's own record. The gate on it is unchanged: both labels, closed as not planned, and a first line naming a change.
- `_gh()` still has no timeout.

**Done well:**
- The filter sits in core, and the tracker only reports the association, which matches the rule that core decides.
- The test checks the comment's shape, that the member's reason wins over a drive-by's earlier one, and that the drive-by comment alone gives an empty reason. The builder broke the trust check on purpose and watched the test fail.

**What I checked and ran:**
- Read the builder's report (`patch-1.md`), `patch-1.ask.md`, the gate record (`patch-1.gate.md`: PASS, `Scope: round`), `decision.md`, `decisions.md`, my round-1 review, and the diff of the four paths against `1ec5ec9`.
- Searched for every caller of `issue_drop()` and `dropped_issues()`, and for where `TRUSTED` is defined and bound.
- Ran two tests by name, `tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone` and `tests/test_retro.py::test_an_issue_drop_reaches_every_reader`. Both pass.
