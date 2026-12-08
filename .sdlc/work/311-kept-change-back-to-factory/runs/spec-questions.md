
Resolved from the code:
- **Where the ejection reason is written:** `land_verdict()`'s kept branch in `landing.py`. `landing.py:3220` is `_run_end()`, which only records it.
- **Can a rerun already make the fix after an ejection?** Yes, with no new train state. The pre-train commit is the landing commit, the new round is opened by the stack or `_fresh_round()`, and `land-fix --ask` takes that unanswered round. What was missing is a signal, so the question gets asked (R3).
- **Does the commit already say a fix was made?** No. `land_message()` runs before the fix and every amend is `--no-edit`, so R8 is new code, not existing behaviour.
- **Nits:** the intent names none, so the Requirements section has no `Nits taken in:` line and none is taken in.

Left for you:
- **What counts as "a fix already tried for the same kept lines".** This draft counts any fix after a kept round: a second keep then ships by hand, even if the reviewers kept different lines. Matching by text would catch only truly identical lines, but reworded repeats would loop through more paid rounds.
- **Autopilot and a kept change.** This draft gives autopilot only the new signal kind at its default weight. Autopilot can't ask for a fix, so it could reland a kept change, and a fresh round would probably keep it again. Holding such a change (a `hold_causes()` entry) would stop that loop, but it widens the change into autopilot.
- **The commit paragraph (R8).** It is in the intent's Outcome. Dropping it would leave the fact recorded only in `build/land-*.ask.md` and the `fixed` signal, and the change would be smaller.
