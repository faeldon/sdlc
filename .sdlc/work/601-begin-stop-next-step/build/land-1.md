I resolved the one conflict in `docs/REFERENCE.md`, in the board's landing paragraph. I ran no tests, because the conflict is prose only.

- **From 601 (this change):** I kept its added clause. It says a change `train --begin` left out, whose branch is behind, names the stop's own reason and way on, then `/sdlc-factory:land`. It sits after "`/sdlc:close` after;".
- **From the earlier changes in the train:** I kept the HEAD text for the rest. That is the train-patches paragraph, with its patch rounds, the three-round limit, the ejection with `cause` `patch`, and autopilot's train ejecting a change the gate found at fault.
- **What I dropped:** 601's side still carried the older sentence that the landing never edits code. The train-patches change replaced it, so I dropped it rather than keep both.

I noticed nothing else worth reporting.

## Evidence

```
$ grep -c '^<<<<<<<\|^=======\|^>>>>>>>' docs/REFERENCE.md
```
It printed 0 (no conflict markers left). I ran it unpiped; grep exits 1 when it finds no match, so this isn't a green exit.
