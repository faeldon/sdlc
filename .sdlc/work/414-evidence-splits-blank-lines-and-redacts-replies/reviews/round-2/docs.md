VERDICT: PASS

Both changes kept from round 1 were made in `plugins/factory/README.md`:
- **Line 959:** the `[evidence]` comment now says each match is written as `<redacted>` "in a record's commands, output and whys, and in the filed reply".
- **Line 1029:** the sentence that said a reply could be edited out by hand is replaced. It now reads "The reply the record sits beside is filed with each match written the same way, and `defuse` rewrites one filed before the rule."

## Notes
- NIT: plugins/factory/README.md:~1023: the README doesn't mention the blank-line split of a call, or that comment-only lines are handled. `evidence.py`'s docstring covers both. {docs S low}
- Done well: the rework added the filed-reply case to the existing redact comment and the existing paragraph. It added no new section and no duplicate text.
- I read the README at lines 957–962 and 1025–1033. I ran no commands.
