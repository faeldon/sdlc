VERDICT: PASS

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. Both show the Machine strip with an empty Gate queue (`no step waits for a slot`). Neither screenshot has a queue row, so I couldn't check the new row layout visually. I judged the strip itself, and it fits at both widths. At 390px the three parts stack, and nothing overflows or clips.
- Last round's kept change is made. `docs/REFERENCE.md:2033` now reads "its place, change number, kind and step, which wait it is and how long it has waited, its weight, level (with why it is urgent), dependents and folder on hover". That matches the wording I was asked to apply.
- The example at line 2032, `1. 003 gate · memory pressure · waited 2m`, still has no step. That is allowed, because the kept change let the shorthand stand.
- The `status` paragraph around line 1997 describes the wait wording and the older-writer fallback. It agrees with the Machine strip text.
- The strip uses the same typography, muted labels and wait colours as the rest of the board. The empty state is a short line that reads clearly in both layouts.
