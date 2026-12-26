VERDICT: PASS

- NIT: docs/REFERENCE.md:1243: the "Grooming the register" paragraph says `inbox-commit --groomed` records the groom, but the later "Filing, changing and retiring an entry" section never mentions the `--groomed` flag. {docs S low}
- NIT: docs/REFERENCE.md:1232: the paragraph is one long block that runs the facts, the proposal and the recording together. Splitting it into two would read better. {docs S low}

## Notes

Done well:
- The diff documents the new `[register] groom_after_changes` key in the config sample. The sample shows the default of 10 and `0` = off, and both match `DEFAULTS` at `sdlc.py:450`.
- It explains the status nudge, the `Sdlc-Groomed` trailer and `GROOM_RECORD`. That's in REFERENCE, FEATURES, PROCESS and the README.
- The CONTRIBUTING branch-file row now lists `groom.md`, and the status skill's order of picks now includes `Groom due`.
- Each fact is said in one place and the other docs point to it.

I read:
- `intent.md`
- The diff for README, CONTRIBUTING, FEATURES, PROCESS, REFERENCE and the `idea` and `status` skills
- Greps of `sdlc.py` for the key, `GROOM_RECORD` and the trailer

I did not read `groom.md` or the whole `sdlc.py` diff. AGENTS.md needed no change, since the new writes follow the rules it already states.
