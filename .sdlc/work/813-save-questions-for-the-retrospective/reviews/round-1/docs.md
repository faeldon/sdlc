VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:3644: the reflowed placeholder line now runs well past the wrapping of its neighbours. Rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:3741: the same applies to "file, rebuilding it when stale, and `/sdlc:survey` reads it only while…". {docs S low}
- Done well: the change adds the new feature to every doc that needs it, and nothing is said twice.
  - REFERENCE.md gets the full contract in *Your own questions*: parameters, guard, 10-second limit, 20-row cap, the `questions` entry fields, and the `off` and replace rules.
  - CONTRIBUTING.md gets the new `questions/` rows in its reload table and its layout table.
  - The `change_records.py` row is updated to match.
  - FEATURES.md, the retro skill's JSON field list and the retro template note are updated too.
  - The `{{questions}}` placeholder is listed as optional for template overrides, and the records paragraph now says the retrospective reads the same file.
- I found no doc the diff makes false. No stale lines were named. I did not re-check the `README.md` or `AGENTS.md` pointers, but nothing in them contradicts the diff, and `AGENTS.md`'s `retro()` paragraph doesn't go into this detail.
- Read: intent.md, the full diff of docs, skills and templates, the two shipped `questions/*.sql` files, and the grep of "questions" across README.md, AGENTS.md and CONTRIBUTING.md. I ran no commands beyond reading. I didn't read the code in `retro.py` or `change_records.py` line by line, so I took the documented limits (10 seconds, 20 rows, the entry fields) from the docs. If those figures are wrong, the code would settle it.
