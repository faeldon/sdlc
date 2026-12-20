DECISION: READY

**Why:** The change edits only `plugins/factory/agents/builder.md` and `plugins/factory/README.md`, and pins both rules with `checks.md` checks. All three round-1 reviewers returned PASS with no Critical or Required findings. The gate record `build/round-1.gate.md` is PASS. The builder showed that `sdlc.py accept 492` failed all three checks before the prompt edit and passes after it. This is a Tier 1 change, so I read its Approach in place of a spec. The report stays within the evidence contract: only the green run is cited, and the negated `! git grep` form is supported.

**Open items:** none. Two reviewer nits remain, both low:
- The docs search doesn't name `[docs] context` and `[docs] reviewed` (code reviewer).
- The docs-restate paragraph would read better under its own heading (docs reviewer).

**Decisions to confirm:** none. There is no `decisions.md`, so no blocking or default lines are open.

- SHOWN: The reviewers read the three `checks.md` checks and expect each to exit 0, but none ran them. The builder's own `accept` run is the only run of them, and it was green. — worth seeing, since the pin is only as good as that run.
- SHOWN: The new proof step also forbids `git checkout`, which the intent didn't list. — a small tightening beyond the intent, and it doesn't conflict with it.

**For the person at ship:**
- Look first at `plugins/factory/agents/builder.md`: step 3 (*Prove it can fail*), *The lists your docs restate* at the top of *What you return*, and the *Rework rounds* paragraph.
- Then look at the one new README bullet, *Proved before it is handed back*.
- No published interface is touched. The report line kinds are unchanged and no script was edited.

- IMPACT: patch — the factory builder's prompt gets better, and nothing anyone receives has to change.

**Undone items:** there is no `notes.md`, so no `- [ ]` items need a disposition.
