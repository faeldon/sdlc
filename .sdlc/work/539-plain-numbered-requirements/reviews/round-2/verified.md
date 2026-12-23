I've confirmed the defect behind both C1 and C2: `1. **R1. Saving.** …` counts as an item at `HEAD` but no longer does with the new shape pattern. Writing up the verdicts now.

- KEPT: code: C1: plugins/factory/scripts/factory.py:496: a `<n>.` line whose bold stays open past the id (`1. **R1. Saving.** Keeps a draft.`) no longer counts as an `R<n>` item, so the spec is read as a plain list, though `REQ_ITEM_RE` reads it as `R1`
- KEPT: behaviour: C2: plugins/factory/scripts/factory.py:495: same defect. `1. **R<n>. Title.** text` specs are read as plain, so the item text keeps `**R<n>. Title.**` and an edit can drop the id and title. This breaks "a spec holding any `R<n>` item reads exactly as it does today". The fix must still stop an edit's words from turning a plain list into an `R<n>` one (`_plain_words()` has to handle the open-bold opening), and needs a test

## Notes

- **What I ran:** `git status`, `git diff`, and a read of `factory.py` and `metrics.py`. I also ran a small `python3 -I` check of the patterns taken from `factory.py`:

| Line | `REQ_ITEM_RE` | `REQ_SHAPE_RE` | `REQ_PLAIN_RE` |
|---|---|---|---|
| `1. **R1. Saving.** Keeps a draft.` | matches | no match | matches |
| `1. **R1.** Keeps.` | matches | matches | matches |
| `- **R1. Saving.** Keeps.` | matches | matches | no match |

- **Not checked:** C2's history count (72 of 299 `spec.md` versions read differently). The verdict doesn't depend on it.
- **For the builder:** fix C1 and C2 together. Keep the earlier settled answer intact, with its tests for `R2 (…)` and `**R2 (…)**` words. `**R2 (list)**` should stay as written on a plain list. Only an opening that would make the line match the widened pattern needs stripping.
- **Other:** my first shell command didn't run because the machine's slots stayed short for about 300 s. The reruns worked. I didn't run the gate; I saw `GATE: PASS` for round 2 in `build/round-2.gate.md`.
