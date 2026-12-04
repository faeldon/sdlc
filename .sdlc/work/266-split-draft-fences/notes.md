# Notes

## The cause

The recorded `runs/spec-draft.md` and `runs/spec-questions.md` hold the recheck's output, which
split cleanly. The raw first replies are in the spec-writers' session transcripts
(`runs/spec-writer.sessions` names them). Both replies wrapped the whole draft in a ` ```markdown `
fence, opened in the preamble. Then came the fence's closing line, a blank line, a bare `---` and
the questions.

`split_draft()` tracked fences only from the frontmatter's closing line on, so it never saw the
wrapper open. It read the wrapper's closing ` ``` ` as a fence opening, and the separator after it
sat "inside" that fence. With no cut, the questions and the closing fence merged into the draft
(240: 338 lines, no questions; 246: 251 lines, no questions). In 246 the draft also held
` ```bash ` blocks. Under CommonMark, their bare closing lines would end the wrapper too early, so
the fix doesn't rely on fence nesting alone.

The fix (`_wrapped_end()`): when the preamble's last line opens a fence, the draft ends at the
first line that would close it and whose next non-blank line is a bare `---` (or the reply's end).
The questions follow that `---`. Run on the two raw replies, it now gives 301 draft lines and 34
lines of questions for 240, and 239 and 9 for 246.

## Follow-ups

- [x] The spec-writer's prompt could ask for an unwrapped draft. Both writers wrapped it, and → seed: 2026-12-04-57
  240's person had to ask for the fence to go.
