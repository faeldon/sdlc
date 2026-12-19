VERDICT: PASS

The docs match the diff. I found no false line and no missing one.

- `docs/REFERENCE.md` (Machine strip, about line 1253) says the age follows the memory word, the exact time stays on hover, and both words read `stale` and muted with no load bar past five minutes. It says `status` gives the same age after its `cpu` figure. All of that matches `machineLine()`, `MACHINE_STALE_SECONDS = 300` and the `print_status` change.
- `plugins/factory/MACHINE.md` has the new bullet. Its examples (`cpu stale`, `mem stale · 2h 0m ago`) match the code: the `cpu` span carries no age, and the memory span does. The "when the board last read its state" wording fits, because the age is counted from `st.at`, the time the state was served. `board.py` already sets `at: now`, so no state change was needed.
- `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` make no claim about this strip, so nothing in them went stale. No stale lines were named.
- Following R1 and R2, I didn't ask for any `dur()` doc. The change's `dur()` Outcome bullet isn't in the diff, and `dur()` isn't changed. `intent.md` still names `dur()` in its Outcome and Approach, but that's the intent's text, not a doc I review, and R2 only removed the nit-taken line.

## Notes
- NIT: docs/REFERENCE.md:1256: the sentence runs `mem ok · 3m ago` and `status says the same age` close together, which could read as if `status` also goes stale. It doesn't: it only prints the age. {docs S low}
- Done well: the same rule is stated in both docs without contradiction, and it names the bound (five minutes) and the reason a reading ages (a step takes one only as it waits for slots).
- Read: the full diff and `git status`, `intent.md`, and `docs/REFERENCE.md` and `plugins/factory/MACHINE.md` around the edits. I checked `AGENTS.md` and `README.md` by grep for any claim about the strip, and ran `grep` for `_ago` and `"at":` in the scripts. I didn't open `docs/CONTRIBUTING.md`, `spec.md` or `plan.md`; the first would only matter if it described the strip, and a Tier 1 change has no spec or plan.
