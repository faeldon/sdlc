VERDICT: PASS

No doc says something false after this diff. I found no remaining mention of the old `serves: empty` error in any doc, and the stale-lines list was empty. The new REFERENCE.md sentence matches the code: `serves_of()` reads `[]` and a bare `serves:` as None, and the output check still reports the missing-line gap.

## Notes
- NIT: docs/REFERENCE.md:1416: the added sentence leaves the following line far past the file's wrap width ("Each change is held to the product doc…"). Re-wrap the paragraph. {docs S low}
- Done well: the doc change is one short sentence, put in the paragraph that already covers a missing `serves` line. It states both halves of the behaviour: `[]` reads as no line, and ship, sync and close still refuse it.
- Read: AGENTS.md, docs/REFERENCE.md (the changed hunk and its surroundings), the diff, the 447 intent, and a grep of the docs for the old error text. I didn't open README.md or docs/CONTRIBUTING.md. The grep for `serves: empty` and `serves: []` covered every `.md` and `.py` file outside tests and the change folder, and turned up nothing in them.
