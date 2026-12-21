DECISION: READY

**Why:** Both outcomes are built, and each has a test that fails without the change. The hook test pins the name-led form and the rank order. The `tell` test pins that an in-text `R<n> (` is accepted and a line-start id is still refused. All three reviewers returned PASS. The gate record is green. Nothing in the reviews says the spec was wrong.

**Open items:** None. The behaviour reviewer's one finding is D3 in `decisions.md`, a note that the clash pattern is slightly broader than the Approach's. It is the same call as D2, and the code reviewer agreed with it.

**Decisions to confirm:**
- SETTLED: D1: The intent's Approach says "name and its words" only. The problem it fixes is the context the hook takes up. `status` still shows the clarified-from and how-to-check words, and the hook's constraints are untouched (code review, round 1).
- SETTLED: D2: The Outcome says a line that starts with the id still refuses. The Approach's checkbox-required pattern would let `tell` write a duplicate R2 beside the unreadable `  R2 (…` line. `test_tell_refuses_outside_build` and the new clash test both pass with the optional checkbox (code review, round 1). D3 is this same breadth, which the behaviour reviewer called harmless.

**What the person should see at the landing:**
- SHOWN: The clash pattern is `^\s*(?:- \[[ x]\] )?R<n> \(`, so a bare `R<n> (` at a line's start also clashes. The Approach's pattern was narrower. This is D2 and D3, and it is deliberate.
- SHOWN: `plugins/factory/README.md:932` could add "led by name, as `status` shows them" to its hook description. The docs reviewer marked it optional, and no doc is false as it stands.

**For the person at ship:** Look first at `cmd_instruct_hook()` and `cmd_tell()` in `plugins/factory/scripts/factory.py`. Then read the two new tests, `test_the_hook_leads_a_named_line_with_its_name` and `test_tell_clashes_only_on_an_id_at_a_lines_start`. No published interface is touched.

- IMPACT: patch — the supervisor's hook text is now name-led, and `tell` stops refusing on an `R<n> (` that appears inside a line's text.

There is no `notes.md`, so there are no undone items.
