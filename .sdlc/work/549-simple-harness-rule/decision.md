DECISION: READY

**Why:** All three reviewers passed round 1, and every outcome this change can meet now is in the diff, each with a `checks.md` check that would fail without it. The round gate (`./check.sh --round`) is green, and I read the new sections in `.sdlc/PRODUCT.md`, `AGENTS.md` and `.sdlc/REVIEW.md`. The only things left are two low nits and one follow-up in `notes.md`.

**Open items:** no unresolved CHANGE. Two nits were weighed `minor` in `findings.md`:
- F1 (code): `AGENTS.md:48` says the Principles "are said there alone", then nearly repeats the fourth one. The intent's Approach asks for that sentence.
- F2 (docs): `docs/CONTRIBUTING.md`'s *Design philosophy* doesn't point at the Principles. This is the `notes.md` item below.

**Decisions to confirm:**
- SETTLED: D1: the intent's Outcome requires I1 to be scored done "by this change's `proposed:` line", so the line has to exist. `intent.md` now holds `proposed: [I1]`, and a check in `checks.md` covers it.

**For the person at the landing:**
- SHOWN: the wording of the four principles and the new bet in `.sdlc/PRODUCT.md`, and the Pass 3 class in `.sdlc/REVIEW.md` — later changes to this repo will be designed and reviewed against these words.

**For the person at ship:** read `## Principles` and the new bet in `.sdlc/PRODUCT.md` first, then the `## Design rule` section in `AGENTS.md` and `## Pass 3` in `.sdlc/REVIEW.md`. No published interface is touched. The `- O<n>.` outcome lines are unchanged by the reviewers' account.

- IMPACT: none — only this repo's own process docs and agent guidance change, so nothing a host receives behaves differently.

- UNDONE: `docs/CONTRIBUTING.md`'s *Design philosophy* covers `AGENTS.md`'s ground for a person, and doesn't point at the product doc's *Principles*. Left alone: the Approach names three docs. → nit: docs/CONTRIBUTING.md: Design philosophy points at the product doc's Principles {docs S low}
