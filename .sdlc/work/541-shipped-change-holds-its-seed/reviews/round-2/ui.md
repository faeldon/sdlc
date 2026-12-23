VERDICT: PASS

## Notes

**Screenshots read:** `round-2/ui/index-1280x800.png` and `round-2/ui/index-390x844.png`.

**Kept change:** the rework made it. `docs/REFERENCE.md:1454` now says the Seeds button counts seeds "that no change holds, whether open or shipped and not yet closed". That matches `board.py`'s `register()`, which returns `startable` from `a["holding"]`.

**Does well:** the change moves only the number on the existing Seeds button (3 in these shots) and adds no styling. The button keeps its filled accent and count chip, stays first in the header, and its label and number are easy to read at both widths. At 390px the header's state links wrap onto new lines with no clipping or sideways scroll.

**Smaller findings:**
- `docs/REFERENCE.md:1455`: the edited line now runs well past the wrap width of the lines around it. It renders the same, so reflowing it is optional.
- The screenshots can't show whether a shipped, unclosed change's seeds are left out of the count, or the drawer's contents, because the drawer is closed. The count rests on the code and its tests, not on these images.
