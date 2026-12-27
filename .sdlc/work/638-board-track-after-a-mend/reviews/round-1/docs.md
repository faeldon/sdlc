VERDICT: PASS

No doc says something false after this diff. I read the diff and the doc text; I ran no commands and no tests.

- The new `docs/REFERENCE.md` passage matches the code. `board.py` labels the step `decided D<n>` or `directed`. `sdlc.py`'s `answer_words()` gives the `acting on your answer to D<n>` and `your direction` wording. `status` marks the card `answering`.
- The `plugins/factory/README.md` session-record line now lists the start time and the decision a `decided` task answers. This matches the `started` and `decided` fields that `cmd_agent` now writes.
- The new README bullet names `answer_running()` and `SESSION_GLOB`, which are real. Moving the glob into `run_records.py` is described in the `factory.py` comment.
- No doc I read mentions `AFTER: mend`, `ROLE:` or `runs/step.md`'s fields. Neither `README.md` nor `docs/CONTRIBUTING.md` mentions the changed behaviour, and `AGENTS.md` doesn't either. None of them needed an edit.

## Notes
- NIT: docs/REFERENCE.md:1601: the new sentence is bolted onto a paragraph that already runs long, with a line break mid-sentence ("A" then the next line). It is correct as written. A short paragraph break would help a reader. {docs S low}
- Done well: the user-facing contract (`answering`, the `next` wording, the step labels) is stated once in REFERENCE, and the factory README documents the file-level detail. The pointer from the `factory.py` comment to `run_records.SESSION_GLOB` is a good one.
- I did not check that the unchanged text in REFERENCE and the factory README doesn't describe a paused `decide` after a `mend` as having no track. A grep for `AFTER:` found nothing in either doc.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md (grep for `mend`), docs/REFERENCE.md and plugins/factory/README.md (the diff hunks).
