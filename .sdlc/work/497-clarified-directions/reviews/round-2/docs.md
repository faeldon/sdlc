VERDICT: PASS

Both kept docs changes were made. `docs/REFERENCE.md:910` now lists a clarified line's `clarified from:` words. The *Directions* lead at ~2481 now says the line holds their words, or with `--clarified` a text they approved as shown.

I did not run any tests, so I haven't checked the kept code fix against its test. The code change is also in place. `cmd_tell` (`factory.py:8869`) now ends a finding's run at a blank line, because `"\n"[:1]` is not in `(" ", "\t")`.

## Notes
- NIT: plugins/factory/README.md:875: the paragraph still wraps oddly: "…its session hasn't been" is followed by a short line, `session hasn't been`, and then a line starting "sent". Reflow it. {docs S low}
- Done well: the `clarified from:` behaviour is stated once in REFERENCE.md (~2517) and pointed to from the *Your instructions* paragraph.
- Read: the REFERENCE.md lines at 905–915, 2478–2520, the `cmd_tell` loop in `factory.py`, and the factory README at ~870–880.
