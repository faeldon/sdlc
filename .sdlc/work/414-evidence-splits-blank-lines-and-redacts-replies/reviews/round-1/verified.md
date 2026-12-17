- KEPT: docs: C1: plugins/factory/README.md:1029: the sentence "a pattern in it can be edited out by hand" is now false. This diff files the reply through `_host_redacted()`, and `forbidden_lines()` and `cmd_defuse` now cover a reply that has an evidence record.
- KEPT: docs: C2: plugins/factory/README.md:959: the `[evidence] redact` comment names only a record's commands, output and whys, but the filed reply is now redacted too.

## Notes
- Both changes are in `untouched`, because the diff never edits the README. I kept them anyway, since this change is what made those two README lines stale. The code they describe is not pre-existing.
- I ran no tests. I read the diff of `factory.py`, which contains `_host_redacted()`, the `cmd_agent` filing path, `forbidden_lines()` and `cmd_defuse`. I did not read the gate record.
