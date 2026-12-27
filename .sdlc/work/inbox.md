# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-27-29] [idea] Give `train --stop` its own refusal wording for left edits that won't apply

Left undone by 634-put-back-keeps-a-stopped-rounds-edits, carried forward when it landed: R6's refusal names `train --eject <NNN>` as the way on, and `--stop` reports the same words (as the spec asks), though a stopped train has no change left to eject: after a `--stop` the way on is to keep or discard the edits and reset the branch by hand. The 581 "won't apply" refusal has the same gap. A wording for `--stop` alone would need `_put_back()` to know its caller.
See .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/notes.md in its commit.
Raised 2026-12-27.
