DECISION: READY

**Why:** Round 2 is PASS from all five reviewers, both kept changes from round 1 are fixed with tests for them, and the reviewers found code and a test for every requirement. The round-2 gate passed on its second attempt (`Scope: round`, so the full `check` still runs at landing), and the one undone item is a narrow race that R14 doesn't cover.

**Open items**
- None. No CHANGE is unresolved.

**Decisions to confirm**
- None. The change folder has no `decisions.md`.

**For the person at ship**
- Look first at `read_nit_proposal()` in `plugins/factory/scripts/landing.py`, where two limits remain, both weighed minor in `findings.md`:
  - A one-word label such as `Docs: …` is still filed as a nit with `Paths: Docs` (F8). It matches no file, though the landing's question shows it before anything is filed.
  - A real path with parentheses, such as `app/(admin)/page.tsx`, is carried as a seed saying it names no path (F9).
- Then look at `_dispose()` in the same file, which writes the `[nit]` entry, and at `offered_nits()` and `nits_beyond()` in `plugins/factory/scripts/factory.py`.
- The `decision.md` format gains `→ nit:`. You approved this in the spec's *Contracts touched*.
- `seed`'s output gains `offered_nits`, approved as spec R12. `start`'s JSON also gains `nits_beyond`, which `plan.md`'s "As built" paragraph records.
- The reviewers read `checks.md` against the diff but did not run it.
- No one has run a real factory landing with a live approver proposing a `→ nit:`. The spec's Verification leaves that to you, along with any skill cases `preflight` names.

- IMPACT: minor — the factory can now file an undone note as a `[nit]` and offers open nits on a change's paths to its drafts; today's replies read as before and no one has to do anything differently.

**Undone items**
- UNDONE: `open-seed` doesn't check again that a nit the drafts take in beyond the group is still free at the yes: `start` refuses one claimed when it asks (R14), but a change opened between the question and the yes could claim it, and both would then retire it. → seed: Have open-seed recheck that nits taken in beyond the group are still free
