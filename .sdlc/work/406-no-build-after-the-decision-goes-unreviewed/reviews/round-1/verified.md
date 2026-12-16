Both changes are real contradictions in the diff. I have what I need to answer.

- KEPT: docs: C1: plugins/factory/README.md:683: README and the `decided_after_decision()` text say the answer "stays in the ledger/decisions.md", but the build skill says to write no answer into `decisions.md`
- KEPT: docs: C2: plugins/factory/README.md:683: the README says "once the change is handed back" and the skill says "once the change is at `stage: test`". The refusal text also covers an ESCALATE, which is never handed back and goes to `/sdlc-factory:build`. The wording needs to be the same in all three places

## Notes
- I read the diff of `README.md` and `build/SKILL.md`, and `decided_after_decision()` in `factory.py`. I ran no tests.
- The three texts disagree as C1 and C2 describe. The README says the answer "stays in the ledger". The `factory.py` docstring and refusal string say it "stays in decisions.md". `SKILL.md` says to "write no answer into `decisions.md`". The two timing phrases, "handed back" and "at `stage: test`", also differ. The refusal text already separates the READY and ESCALATE cases, which the two docs don't.
- Two Bash calls were refused because the machine's slots were short. I retried and they ran.
