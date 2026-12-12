VERDICT: PASS

## Notes

All six kept changes are done:
- **R5's verdict order:** `test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop` has a proposal named by both a closed and a dropped change, one now struck `Dropped`, and one gone from the doc.
- **D2:** the same test covers an open change at `stage: dropped`.
- **R8:** the new parameter case covers `I` lines with no heading.
- **R9:** `test_the_report_counts_the_proposed_intents` asserts `intents 1 of 2`.
- **R12:** the test now asserts the whole stop sentence.
- **Docs:** `docs/REFERENCE.md` and `templates/direction.md` now say a proposed line stays open until a retrospective strikes it. That matches `cmd_retro_commit()`, which refuses a doc that drops an open `I` id.

The `scripts/retro.py:664` nit handed to the builder is covered too. The `.sdlc/setup.json` change records version 1.14.1, the version in `plugin.json`, and the new template hash.

Both round 1 nits are still true:
- NIT: scripts/sdlc.py:8694: only goals join indented continuation lines, so a hand-wrapped `- I<n>.` title is cut at its first line in `direction.intents` and in the `same_title` comparison. Join the lines for `intent` as well. {robustness S low}
- NIT: skills/intent/SKILL.md:72: the new proposed-intent paragraph was inserted before the existing "Note `docs.project.fields`…" sentences, so those notes about `config` now read as part of the `I<n>` case. Start them on their own paragraph. {docs S low}

**Done well:** the new ordering test puts every competing verdict in one fixture. Its last assertion, that no row has `same_title`, also pins the filter that keeps a named change from being raised as a question.

**What I ran:** I ran `git status`, `git diff` and file reads only, with no tests. The gate record (`build/round-2.gate.md`) is green with `Scope: round`, so it covers the tests the round check picked; the landing gate runs the whole suite.
