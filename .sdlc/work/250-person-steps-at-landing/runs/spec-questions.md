
**Resolved:**
- **Where are steps held?** In the builder reports alone (`build/round-<N>.md` of the current run), read by `factory.person_steps()`. No copy is made, so nothing an agent or `accept` could run sits beside `checks.md`.
- **Own clause or fourth answer?** Its own clause, `its person's steps run or confirmed by you as shown`. There is no new answer: the WAIT allows at most four, and `leave one out` covers a step the person couldn't do.
- **Refuse a line with no requirement or no who/what?** No mend. Only an empty answer (`none`, `n/a`) is filtered, as `UNTESTABLE` does. Tier 1 changes have no `R<n>`, and "names a who" is not something the script can judge.
- **Is the approver told?** Yes, in a new `## person` prompt part. It is asked to judge the change as if each step is done at the landing, and to ESCALATE if a step stands in for a test the repo could run.
- **Autopilot:** `land_batch()` holds a change with a `person` signal, beside its `cases` hold. This change itself is held by autopilot because it touches the plugin's own code.

**Left for the person:**
- **`/sdlc:ship` by hand** (a change `land-check` excludes) does not show person's steps. Should ship's preflight read them too? That would mean core reading `- PERSON:` through a pinned copy in `scripts/factory_records.py`. Left out to keep scope to the intent.
- **The board.** It doesn't show a change's person's steps on its card. Adding them is a small follow-up through `factory_records.py`, if wanted.
