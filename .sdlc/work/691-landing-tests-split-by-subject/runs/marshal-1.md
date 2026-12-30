I'm putting 739 first and 691 last.

- **No ordering constraints:** the two changes share no paths and neither depends on the other, so nothing forces one ahead of the other.
- **Size settles it:** 691 is +18536 −17648 lines and rewrites the train's and landing's test files into new files by subject. A red tip is most likely to come from it.
- **Risk is close to even:** 739 is small (+624 −91) but touches three sensitive paths (`closing.py`, `land_change.py`, `register_github.py`). 691 touches one (`landing.py`). Both carry sensitive paths, so the landing isn't automatic for either one.
- **The order protects 739:** with 739 underneath, a fault in 691's test split can be patched or put back without holding 739's close up.

No change has become ready since the train began, so there's nothing to add.

RULING: ORDER 739-a-held-entry-whose-id-is-taken-lands-once, 691-landing-tests-split-by-subject
WHY: no overlaps or dependencies; 691 is the much larger change (an ~18k-line test reorganisation), so it goes last, letting the small, self-contained 739 close beneath it
