- KEPT: code: C1: plugins/factory/agents/arbiter.md:53: "the landing reviews the diff again either way" is false for `/sdlc-factory:land`, where the factory's rounds stand in for ship's review; only a hand ship reviews again
- KEPT: code: C2: plugins/factory/agents/approver.md:13: the line promises a review by the landing and a person's approval of every commit, but a factory landing has no review of its own and a clear batch approves itself
- KEPT: behaviour: C3: plugins/factory/agents/arbiter.md:53: same false second review (as C1); the fix must also pass the change's second check, which rejects "`/sdlc:ship` reviews the diff"
- KEPT: behaviour: C4: plugins/factory/agents/approver.md:13: same defect as C2; keep "its own review" for the hand ship only, and don't promise a person approves every factory landing
- KEPT: docs: C5: plugins/factory/agents/approver.md:12-14: same defect as C2, and "Nothing reaches `main` on your word" needs rechecking against a batch that lands with `by=auto`
- KEPT: docs: C6: plugins/factory/agents/arbiter.md:53: same defect as C1; the arbiter weighs its drops by this sentence, so it must not promise a second review at the factory landing

## Notes

- **What I read:** `git status`, the diff of `approver.md` and `arbiter.md`, `intent.md`, `plan.md`, `checks.md`, the opening of `plugins/factory/skills/land/SKILL.md` and part of the factory README. I ran no tests.
- **Gate record:** `build/round-1.gate.md` opens with `GATE: PASS`. Its attempt 1 failed. I did not rerun the gate.
- **Duplicates:** C1, C3 and C6 are one fix in `arbiter.md`. C2, C4 and C5 are one fix in `approver.md`.
- **Check conflict:** C5's suggested wording includes "`/sdlc:ship` shows it", which the second section of `checks.md` rejects. Word the fix differently, for example "for a change shipped by hand, `/sdlc:ship` puts it beside its own review". The same applies to "`/sdlc:ship` reviews the diff" in `arbiter.md`.
- **Test pins:** a grep of `tests/` for the sentences being changed found no test that pins them.
- **"Nothing reaches `main` on your word":** an ESCALATE is a risk signal, but a READY with no other signal can land without a person being asked. The sentence should be qualified or dropped. The approver's "never commit, push, merge or change a file" stays.
