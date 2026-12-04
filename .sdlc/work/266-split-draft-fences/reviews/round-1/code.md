VERDICT: PASS

The fix reads correctly against the intent. The tier is 1, so there is no spec or plan; I judged it against the intent's Outcome and Constraints.

## Notes
- The cause is named in `notes.md`. It comes from the two raw replies in the session transcripts, which settles the intent's open question. Both writers wrapped the draft in a ```` ```markdown ```` fence opened in the preamble, and the old split only tracked fences from the frontmatter on.
- `_wrapped_end()` ends the wrapper at the first closing line that is followed by a bare `---` or the end of the reply. That is why 246's inner ```` ```bash ```` blocks don't end it early. The draft stays the reply's own characters, as the contract requires, and a `---` inside a fence is still draft text.
- Tests cover both recorded shapes (240 plain, 246 with nested fences), a wrapper with no questions after it, and a wrapper that never closes, which falls back to the old behaviour. I read the diff and the tests but did not run them. The gate passed with the tree unchanged.
- NIT: `plugins/factory/scripts/factory.py:~5840`: a wrapped draft that holds a ```` ``` ```` closing line followed by a bare `---` rule (say, a bash block, then a horizontal rule) would end early. The reply is then split by the questions, so the draft is cut where the closing line sits. It is a rare shape, and the first closing line followed by `---` is the only signal available, so it is worth a line in the docstring {docs S low}
- The `notes.md` follow-up, asking the spec-writer's prompt for an unwrapped draft, is a sensible follow-up and I raised nothing further on it.
