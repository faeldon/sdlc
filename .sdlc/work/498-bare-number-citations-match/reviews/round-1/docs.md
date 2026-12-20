VERDICT: PASS

No doc I read is now false, and the diff adds nothing a reader would need that isn't already said. The change is internal to the evidence judge. It makes the judge read a reply through `_own_folder()` and then `_placeholders()`, the same two steps the record is written through. It adds no command, key or default.

## Notes
- NIT: plugins/factory/scripts/evidence.py:41: the docstring's "(498)" tag is a bare change number inside a code docstring. This looks like the file's usual style of citing issue numbers (e.g. "(278)", "(300)"), so it is fine here. {docs S low}
- Done well: the `Paths (300)` docstring paragraph was updated in the same diff, so the code's own contract matches the new behaviour.
- Read: the `intent.md` and the diff (`evidence.py` and its test). I grepped AGENTS.md, README.md, docs/ and the factory README for `_own_folder` and for what the evidence judge reads. I found no claim the diff makes false. I did not read CONTRIBUTING.md in full.
