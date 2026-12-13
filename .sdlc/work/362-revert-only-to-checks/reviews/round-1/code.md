VERDICT: PASS

- PREEXISTING: plugins/factory/agents/reviewer-code.md:67: the code reviewer counts "code but no test that would fail without it" as a finding, and line 100 makes a requirement with no test Required. Neither exempts a requirement proved by a `checks.md` section, as `guide/review.md` (Pass 1) does. It can ask for the very suite test this change tells reviewer-test to reject. Add the same "unless only a revert could fail it and `checks.md` holds the check" clause.
- PREEXISTING: plugins/factory/agents/approver.md:55: "a requirement with no test" (also line 112) is always a reason to escalate, with no exemption for a requirement that a sound `checks.md` section proves. Say that such a requirement counts as covered.

## Notes

The intent's outcomes are all in the diff. Spec-writer, `templates/spec.md`, `skills/spec/SKILL.md`, reviewer-test and builder each say it and point at the process doc's *Acceptance*, and each has its own section in `checks.md`. reviewer-test's existing line "A requirement a sound check proves is covered" keeps its new clause consistent with its "every requirement has a test" rule. `.sdlc/setup.json` is rerecorded for the template.

- NIT: plugins/factory/agents/spec-writer.md:41: the bullet still opens "each naming the test that would fail without it", which the new sentence a few lines down then contradicts for revert-only requirements. Say "the test or check that would fail without it". {docs S med}
- NIT: plugins/factory/agents/builder.md:99: the inserted text leaves lines well past the file's wrap width (also `spec-writer.md:47` and `skills/spec/SKILL.md:101`). Reflow them, keeping each phrase `checks.md` greps intact once lines are joined. {style S low}

**Done well:** the edits are small, don't copy the *Acceptance* rule, and the checks join lines before grepping, so a rewrap can't fail them.

**What I ran:** only read-only `git` and `grep`, `cat` and `sed`; no tests and no `checks.md` commands. I compared each check's phrase with the diff by eye, and all five should pass. The gate record shows `./round-check.sh` PASS (round scope, exit 0, tree unchanged); I saw no test count in the part of the record I read. The builder reports 776 tests passing across four test files.
