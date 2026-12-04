VERDICT: PASS

All four outcomes in the intent are met, and the gate record for round 1 is green (`GATE: PASS`, `./check.sh`). I read the diff and the gate record. I did not run any test myself.

- **Overview and decisions paragraph:** both now name `/sdlc-factory:land NNN` from the main checkout. `/sdlc:ship` is left for what land refuses.
- **Step 4:** the heading and the report line now say "ready to land". The report ends with the next step: land first, ship only for a change land refuses.
- **"What's ready" paragraph:** land is the batch path, and ship is only for what land excludes.
- **Test:** `test_the_build_report_names_land_before_ship` covers the Step 4 section, the report part of it before "When the person asks what's ready", and the overview paragraph. For each it asserts `/sdlc-factory:land` appears and that `/sdlc:ship` doesn't come before it.
- **Refusal wording:** the "irreversible path with no `- RECOVER:` line" wording matches what land's own `SKILL.md` says at line 75.

## Notes
- NIT: plugins/factory/skills/build/SKILL.md:67: the line "it escalates, and with it the change. The landing's question shows them all, and `/sdlc-factory:decide NNN`" now runs over the ~100-column wrap the rest of the paragraph keeps; rewrap it {style S low}
- Done well: the test checks the order (land before ship) in three places, not only that land is mentioned, and the edit stays inside the paragraphs the intent names.
- Ran: nothing; I relied on the round-1 gate record.
