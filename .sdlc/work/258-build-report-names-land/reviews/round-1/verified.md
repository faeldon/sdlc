- KEPT: docs: C1: plugins/factory/README.md:60: the diagram quotes `"ready to ship"`, but Step 4 now says `ready to land`
- KEPT: docs: C2: plugins/factory/README.md:72: "says it's ready to ship" and "the order to ship them" describe wording the diff replaced; change them to "ready to land" and "the order to land them"

## Notes
I ran nothing. I read the diff and README.md lines 55–75, and grepped README.md for "ship".

Both changes are in `untouched`, since the diff doesn't edit README.md. I kept them anyway because the staleness comes from this change. The README was correct before the diff changed the build SKILL's Step 4 and its closing paragraph from "ready to ship" to "ready to land". The README now quotes a report line the supervisor no longer says. That is a doc left out of step with the change, not a pre-existing defect.
