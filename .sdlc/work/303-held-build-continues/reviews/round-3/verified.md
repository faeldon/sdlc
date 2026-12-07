I'm arbitrating round 3's one change, C1 (the AGENTS.md count of writes before a WAIT). I've confirmed the new write in the code and I'm writing up the answer now.

- KEPT: docs: C1: AGENTS.md:116 and :257: the "Writes before a WAIT" list says seven and omits the new one, where `start --for build` adds a vouched `RELEASED:` to `runs/held.md` before the build question (`cmd_start()`, `spend_hold()`, D5); add it and make both counts eight

## Notes

- **Why it's kept although `AGENTS.md` is in `untouched`:** this change is what makes the text wrong, so the problem isn't pre-existing.
- **What the code shows:** `cmd_start()` calls `spend_hold()` when an approving hold's `released.starts` is false, nothing is refused and no autopilot run is live. The build skill then asks `start`'s question, so the write comes before the WAIT. `release_state()` is read only for `--for build`.
- **Wording:** the reviewer's proposed sentence matches the code. "Doesn't start" also covers a hold that is still waiting, so running build early spends the yes too.
- **Not the open note:** `notes.md` leaves open whether the factory paragraph should name the approving hold as a deferred approval. That is a separate edit from this list.
- **What I ran:** only reads, `grep`, `git status` and `git diff`. I ran no tests and not the gate. I saw "Validation passed" in `build/round-3.gate.md`, but I didn't read its test count.
