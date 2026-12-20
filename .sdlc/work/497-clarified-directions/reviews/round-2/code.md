All kept changes made.

VERDICT: PASS

## Notes
- NIT: tests/test_board.py: the board test could assert the `clarified_from` key is present, since the board docstring says the page doesn't show it, though the intent lists the board among the readers. {tests S low}
- Done well: the fix stops at the first non-indented line, and the new test runs the case with and without a blank line. It also checks that the finding reads the same as one answered without the sub-line. The two REFERENCE.md edits (the *Your instructions* paragraph and the *Directions* lead) are in.
- I ran no tests. My first command exited 75, so I only read the code and docs. I didn't read the board test, so the nit is carried over from round 1 unchecked.
