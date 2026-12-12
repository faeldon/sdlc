I've read the diff and checked how a changed `checks.md` gets cleared. Writing up the review now.

VERDICT: PASS

## Notes

**Trust boundaries the change touches.** One input crosses a trust boundary: the files the landing-fix builder (an agent) edits inside the change's folder. What changed is that `cmd_land_fix --commit` now counts edits to the folder's top-level `checks.md`, `spec.md`, `plan.md` or `intent.md` as a fix and amends them into the change's commit. Before, those edits counted only when they came with an edit outside the folder. STRIDE:

- **Tampering / elevation through `checks.md` (the one path to running code).** If the fix changes `checks.md`, its hash no longer matches the train's `checks_sha` from `--begin`. So `checks_clearance()` (`landing.py:1378`) asks for both the read-only list and a current `Judged:` approver record with `CHECKS: HARMLESS` before any `accept` runs a changed command. The new train test confirms the approver is asked and that `checks` comes before `review`. A changed check can't run unattended, which matches the intent's constraint.
- **`spec.md`.** It is in `WATCHED` (`factory.py:4206`), so a builder session that edits it still stops at `runs/edited.md`, with a copy of the old text kept. Counting it in `FIX_DOCS` doesn't weaken "no agent edits an approved spec". D2 records this and the docs name only the other three.
- **Run records (`runs/`, `build/`, `decisions.md`).** The match is exact (`p in {rel + doc}`), so a builder can't make a run-record edit or a nested `foo/checks.md` count as a fix. The new `test_land.py` case pins that an edit to run records alone still refuses.
- **Repudiation.** A fix that is only a document edit now says `Fixed while landing (land-<n>): …` in the commit. Before, the workaround (`train --stop` and land again) left nothing in the commit saying a fix was made, so this improves the audit trail.
- **Strays.** Untracked files outside the folder still go through the vouched `land-<n>.untracked` list. Unchanged.

**Medium/Low/Info**

- Info: a fix to `intent.md` can change its frontmatter (`tier:`, `closes:`, `depends_on:`) as well as its prose. This isn't new exposure: `_amend_record()` already amended the whole folder whenever the fix also touched something outside it, and the landing reviewers read the amended commit. But a fix can now be *only* such an edit. A later change could add `intent.md` frontmatter keys to what the landing review flags, or refuse a frontmatter change from a land-fix session. It isn't exploitable as it stands, because the person's own fix words start the session and every reviewer at the run's depth reads the result.

- NIT: plugins/factory/README.md:184: the new line runs past the file's wrap width ("…goes to the approver before it runs. Your words for it go into the change's") {style S low}

**Done well:** the narrow, exact-path allow-list (D1's first option) over "anything in the folder"; reusing the `checks_clearance()` gate that already existed instead of adding a new one; and tests on both sides, a run-records-only edit refused and a document edit accepted, plus the train reaching the gate before `checks`.

**Checked and ran:** I read `intent.md`, `decisions.md`, `build/round-1.gate.md` (PASS, scope round, exit 0) and the full diff of `landing.py`, the README, `skills/land/SKILL.md`, `tests/test_land.py` and `tests/test_train.py`. I also read `checks_clearance()` and `read_checks_record()` (`landing.py:1350-1423`), `cmd_land_fix` (`landing.py:2291-2332`), and `WATCHED`/`session_edits()` (`factory.py:4206-4250`). The change adds no dependencies, secrets, shell construction or new subprocess calls, and I didn't run the gate myself.
