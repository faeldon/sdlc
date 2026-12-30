I resolved the one conflict in `docs/REFERENCE.md`, in the paragraph about the register's send record. No markers remain. I ran no tests, since this was a docs-only merge.

- **From the base branch (691's side):** I kept its rewritten paragraph in full. That covers writes being skipped only when the issue shows them, the move ordering, and the cleanup of an entry held twice.
- **From 739:** I kept its added sentences, placed after the base's "…cleared by one retire." They say that each id close gives a held entry is recorded in the send record before its first write. They also say that a rerun on a clone without the record finds the entry by its text.
- **Not kept from 739:** its older, shorter wording of "A value an edit replaced…". The base already has that sentence in expanded form, so keeping both would have duplicated it.
- **Left alone:** one line is now longer than the file's usual wrapping, "…cleared by one retire. Each id close gives…". I did not reflow it.

## Evidence

- `grep -c '^<<<<<<<\|^>>>>>>>' docs/REFERENCE.md` printed 0.
- I printed lines 1563–1582 of the file, and the merged paragraph reads as described above.
- `git show 8364c625 -- docs/REFERENCE.md` printed nothing, so 691's own diff doesn't touch that file. The base-side text therefore came from `HEAD`, as the conflict showed it.
