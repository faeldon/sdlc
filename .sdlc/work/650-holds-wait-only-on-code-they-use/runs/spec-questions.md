
**Open questions resolved**

- *Does `seed`'s own `depends_on` (from an entry's `After:` seeds) change?* The code answers it: `skills/intent/SKILL.md` line 67 and `autopilot.open_seed()` put an `After:` seed's change on the draft's `depends_on:`. The design doesn't touch it, so R5 kinds it a `dependency`. This follows the intent's recommendation. Making it an overlap would mean changing intake, which is out of this change's scope. It's yours to confirm.
- *The intent asks for the prompt texts to be "pinned where the repo pins prompt wording".* I read that through the process doc's *Acceptance*: a sentence only a deliberate revert could break is checked by a `checks.md` section, not a suite test. So R8 and R9 name `checks.md` sections. If you want suite tests instead, they would sit in `tests/test_skills.py` beside `test_intent_proposes_what_a_change_serves_and_its_gate_names_it`.

**Open questions left for the person**

- *Should the retrospective count dependency holds and overlap holds as a figure now?* The design follows the intent's recommendation: it records the kind (R5, R6) and adds no figure. **Disagreement noted:** the filed entry for 2026-12-28-10 says "so the retrospective counts them apart", and the intent's open question recommends not counting yet. The intent wins here. Choosing "yes" would add a requirement on `retro.py` (reading `held_kinds()` over the window's change folders) and a surface entry in `docs/FEATURES.md`, which makes the change larger.
- *A hold on overlaps alone, none in the same code, still waits on all of them* (intent's Outcome, R3). An alternative would offer no hold at all in that case, but the intent keeps it, so the design does.

**Design notes accounted for**

- Turned down, "hold only on a true API dependency": under Alternatives rejected.
- Kept, the hold one answer away for a real same-code case: R1 (offered second) and R3.
- Where, `holding.py:177` and `:169`: R1 and R3.
- 2026-12-28-11, "let the person still declare one, only not propose it unasked": R8.
- 2026-12-28-11, "the fix is in what the intent-writer and /sdlc:intent propose": R8.
- The measurements (held hours, resolve cost, the tier-matched gap) are evidence, not decisions. They inform R1's one-sentence reason and aren't copied into the spec beyond the intent's own figures.
- No image or file named in the notes was unreadable.

**Left as it is, with why**

- `skills/intent/batch.md`'s `after` grouping, which writes `depends_on:` for a batch's later change, is the person's ordering in a batch run, not a proposal unasked, so R8 leaves it.

**Nits**

- None offered and none named by the intent, so none are taken in, and the Requirements have no `Nits taken in:` line.
