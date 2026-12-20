DECISION: READY

**Why:** The spec's requirements are built and tested by the reviewers' account. Round 2 is all `VERDICT: PASS`, and the round-1 kept changes (the blank-line run in `cmd_tell` and two `REFERENCE.md` edits) are fixed and covered by a test for each case. The `./check.sh --round` gate passed. Nothing suggests the spec was wrong. The two notes items are minor, and none of them would stop a later run.

**Open items:** None. The only remaining findings are NITs: `tests/test_board.py` could assert the `clarified_from` key is present (reviewer-code), and `plugins/factory/README.md:875` wraps oddly (reviewer-docs).

**Decisions to confirm:** There is no `decisions.md` and no open default or blocking line.

**What the person should see at the landing:**
- SHOWN: The board's page doesn't render `clarified_from`. Only `/state.json` and `status` carry it. The spec chose this and the board docstring says so.
- SHOWN: In round 2 the reviewers read the code, the docs and the tests but did not run `checks.md` themselves. The gate and the clarified-tell tests ran green.

**A check only the person runs:**
- PERSON: In a live supervisor session with a change building, give a loose direction that points at something shown only in chat. Check that the dialog previews the exact two lines, that the record option writes the `R<n>` line with its `CLARIFIED FROM:` line under it, and that dismissing records nothing. The maintainer runs this, at ship. It adds to the tests and doesn't replace one: tests already cover the sub-line, the refusals and every reader.

**For the person at ship:** Start with `cmd_tell()` in `plugins/factory/scripts/factory.py`: the finding's indented run, the one person's-write row, and the refusals. Then read the *Words for a running change* section in `plugins/factory/skills/build/SKILL.md`. No published interface is touched that the person hasn't approved. The spec's *Contracts touched* covers the `instruction` row's optional `clarified_from` key.

- IMPACT: minor — a person can now record a supervisor-clarified direction or instruction with their own words kept beside it. Existing lines and rows read unchanged.

- UNDONE: `cmd_tell()`'s clash check (`re.search(rf"\b{ident_r} \(", was)`) searches the whole ledger, so words that name the next id followed by ` (` (for example "R6 (the dashes)") make the next `tell --to direction` refuse. This was already true of a direction's own text. A `CLARIFIED FROM:` line holding the person's loose words makes it a little likelier. A narrower check would match only the start of a line. Left alone: it is outside this change's requirements. → nit: plugins/factory/scripts/factory.py: Narrow `tell`'s next-id clash check to the start of a line {factory S med}
- UNDONE: `plugins/factory/agents/builder.md` line 201 runs a few characters past 100 after this change's rewrap. Nothing lints Markdown width, and rewrapping further would cascade through the rest of the paragraph. → dropped: cosmetic and unlinted, and rewrapping would churn the paragraph for no gain.
