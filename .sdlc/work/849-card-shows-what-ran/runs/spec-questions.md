
Open questions I answered:
- **Does `patch_round_rows()` need one more fact to say a patch round answered a red gate?** Yes. Its rows carry only `builds`. The ask record's `GATE: <change>/build/land-<n>.gate.md attempt <a>` line, written by `open_train_round()` in `patch_round.py`, is passed over by today's readers. R6 adds `answers` and `answered`, matched only in the card's own folder at the gate's last attempt.
- **Does a live landing row mark its step in a cell as well as on the `→ now:` line?** Yes, in a cell too, as your fix 4 and the Outcome say. Where no landing row exists yet, R7 draws a row of the live cell alone.
- **For a landing put back and begun again, what does the foot count from?** From its first step, stops and restarts included. `runs/land-times.jsonl` is only ever appended to (`_record_land()`), and close's lead time counts from its earliest `since`.

Open question left for you:
- **Which words are short enough for an orange cell at card width?** The table uses your words, `reviews 5 · 1 asked for changes` and `arbiter kept 1`. At the narrowest column the reviews cell will probably take a line of its own. `reviews 5 · 1 changes` would share a line but say less. R13 only requires that no cell spills past its card, so either passes it.

Calls I made that nobody discussed:
- **`unattended` stays, on the `→ now:` line.** Fix 8 says only that the `train --run` line goes, and 167 R11 has the page tell a live loop from the lock.
- **A landing's stop follows the same red rule as a stopped patch round (R8),** under the constraint that red stays for what needs the person.
- **A landing row's failed gate says on hover that it ran on the stack.** Your notes call this a "may". No test pins its words.
- **The pin on `read_patch_ask()` is extended, though it isn't one of the new tests you named.** It is an existing test, and it guards a copied reading that a later change to `factory.py` could break by accident.

Notes and the intent:
- Each of the nine fixes is a requirement: 1 → R1, 2 → R5 and R12, 3 → R2–R4, 4 → R7, 5 → R8, 6 → R9, 7 → R10, 8 → R11, 9 → R12.
- The supervisor's readings are in Design or Alternatives rejected: keep `gate –`, no landing gate cell without a record, the empty landing round read as the newest, `set aside`, the clock's source, no pass from `land-times.jsonl`, and the `✗` hover and label. The notes' "which tests pin" wording, for the failed gate's words, yields to your rule that no test asserts hover or label words.
- Left out as the notes say: the landing gate's typical time mixing partial and full gates. It could be its own seed.
- The notes and the intent don't disagree, and the notes name no image or file I couldn't read. The other change landing alongside (843) edits no board file, so the spec names functions rather than line numbers.

Nits: none were offered and the intent names none, so none are taken in.
