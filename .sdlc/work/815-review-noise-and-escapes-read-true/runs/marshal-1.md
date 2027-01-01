I planned this order from the sizes, paths and overlaps listed in the prompt; I didn't open the change folders, because those figures are enough to settle the order.

- **817 goes last.** It is by far the largest (+1038 -82) and the only one touching paths on the sensitive list: `autopilot.py`, `landing.py` and `train.py`.
- **815 goes first.** The others overlap it most. 817 shares five of its paths: `factory.py`, the factory README, `docs/REFERENCE.md`, `scripts/retro.py` and `tests/test_retro.py`. 818 shares two: `docs/REFERENCE.md` and `tests/test_retro.py`.
- **818 goes in the middle.** It is small, touches nothing sensitive, and overlaps the other two only in `docs/REFERENCE.md` and `tests/test_retro.py`.

None of the three depends on another, so any order is allowed. No change has become ready since the train began, so there is nothing to add.

RULING: ORDER 815-review-noise-and-escapes-read-true, 818-retro-skill-says-only-what-misleads, 817-a-landing-records-what-made-it-ask
WHY: 815 is the change the others overlap most, so it goes first; 818 is small and not sensitive, so it goes next; 817 is by far the largest and the only one with sensitive paths, so it goes last.
