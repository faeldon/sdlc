VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:2257: it says `Sdlc-Runtime` "goes on the line after it". The new `Sdlc-Machine` paragraph now sits directly above (line 2243), so "it" reads as the machine line, which that paragraph calls the last line measuring writes. In the code, `Sdlc-Runtime` follows `Sdlc-Lead` and comes before `Sdlc-Spec`, `Sdlc-Use` and `Sdlc-Machine` (`finish()` in `scripts/closing.py`). Edit: move the whole "The machine the change ran on…" paragraph (lines 2243-2255) below the "Where a Tier 2 spec failed…" paragraph, just before "Where a change started is recorded as `Sdlc-Base`". Also change line 2257 to "goes on the line after `Sdlc-Lead`".
- CHANGE: [context] docs/REFERENCE.md:1795: it says of `pipeline` that "a change built by hand is in no other figure" besides `factory` and `by_hand`. The new `classes` and `unknown` count every landed change in the window, hand-built ones included (`_classes(changes)` and the `unknown` sum in `_pipeline()`). Edit: write "a change built by hand is in no other figure but `classes` and `unknown`, which count every change". The `_pipeline()` docstring's "A change built by hand counts only in `by_hand`" needs the same exception.

## Notes

- The class in the docs and the code is cores, memory and arch, with no CPU model or OS name. The prompt quotes your directions to add both, but `decisions.md` records D1 as answered "follow R2 over R1", and its chosen option reads as spec R2 over those directions. I treated that as settled. The docs match what was built, so I ask for no change either way.
- NIT: docs/REFERENCE.md:1811: "`mix` true and each window's shares" reads as if `shares` appear only when `mix` is true. `_mix_notes()` puts `shares` on every note; only the report text limits them to mix notes. {docs S low}
- Done well:
  - The *Metrics* paragraph matches the code on the fields, the class rule, the `machine=partial|none|failed` coverage words and the exclusion of dropped changes.
  - It states the limit of letting close's machine stand for the change's.
  - The FEATURES bullet and the `metrics.py` docstring agree with it.
- Read:
  - The change folder: `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `checks.md`, `build/round-1.md` and `build/round-1.directed.md`.
  - The diff of `docs/` and `scripts/`. I did not review the test changes.
  - `docs/REFERENCE.md`: the *Metrics* and *Retrospectives* passages around the change.
  - `AGENTS.md`, from the session's context. `README.md` and `docs/CONTRIBUTING.md` I only searched for trailer and module mentions, and found nothing the diff makes false.
- Commands: `git status`, `git diff`, `grep`, `sed -n` and `cat`. I ran no tests or gate.
