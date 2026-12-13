DECISION: READY

**Why:** All four of the intent's outcomes are in the files, plus the matching clause in `skills/spec/SKILL.md`, and the code, docs and behaviour reviewers all passed round 1. The gate record shows PASS at round scope (`./round-check.sh`), so the full gate still runs at landing, and nothing in the reviews suggests the approach was wrong.

**Open items**

None. No reviewer left an unresolved CHANGE.

**Decisions to confirm**

None. The change has no `decisions.md`, and the prompt names no open default.

**For the person at ship**

- **Look first at `templates/spec.md`'s Requirements prompt.** Every host that doesn't override the template gets this text. The intent you approved names it under *Affected* and in its Approach, and it changes no heading.
- **Then the two agent rules in `reviewer-test.md` and `builder.md`.** Each now overrides an approved spec that names a suite test for a revert-only requirement, as the intent's Outcome asks.
- **The same rule is still missing from two other prompts.** `reviewer-code.md` and `approver.md` are the two notes below. The reviewer-code one could make a review ask for the very suite test this change rejects.
- **Not verified:** no real spec-writer, builder or reviewer session was run against the new sentences, and no reviewer ran `checks.md`. The builder reports all five checks passing.
- **Two loose ends:** the open question in `intent.md` is answered by the `skills/spec/SKILL.md` edit but not struck. `spec-writer.md`'s bullet still opens "each naming the test that would fail without it" (F3).

**Release impact**

- IMPACT: patch — specs and factory reviews get better at keeping revert-only proofs out of a host's suite, and a host has nothing to change.

**Undone items**

- UNDONE: pre-existing: plugins/factory/agents/reviewer-code.md:67: the code reviewer counts "code but no test that would fail without it" as a finding, and line 100 makes a requirement with no test Required. Neither exempts a requirement proved by a `checks.md` section, as `guide/review.md` (Pass 1) does. It can ask for the very suite test this change tells reviewer-test to reject. Add the same "unless only a revert could fail it and `checks.md` holds the check" clause. → bug: med: plugins/factory/agents/reviewer-code.md: reviewer-code can ask for a suite test for a requirement that checks.md already proves
- UNDONE: pre-existing: plugins/factory/agents/approver.md:55: "a requirement with no test" (also line 112) is always a reason to escalate, with no exemption for a requirement that a sound `checks.md` section proves. Say that such a requirement counts as covered. → bug: low: plugins/factory/agents/approver.md: the approver escalates a requirement that checks.md proves as one with no test

**How to recover**

- RECOVER: templates/spec.md: `git revert` the change's commit, which restores the template and its hash in `.sdlc/setup.json` together:
  - If it has already been released, ship the revert in a new patch release so hosts get the old prompt on update.
  - A spec already scaffolded from the new template keeps the clause in its prompt text; edit it by hand if it matters.
