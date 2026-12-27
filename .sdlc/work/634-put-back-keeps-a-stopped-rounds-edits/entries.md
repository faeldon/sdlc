# 634-put-back-keeps-a-stopped-rounds-edits — entries

## [2026-12-27-29] [idea] Give `train --stop` its own refusal wording for left edits that won't apply

Left undone by 634-put-back-keeps-a-stopped-rounds-edits, carried forward when it landed: R6's refusal names `train --eject <NNN>` as the way on, and `--stop` reports the same words (as the spec asks), though a stopped train has no change left to eject: after a `--stop` the way on is to keep or discard the edits and reset the branch by hand. The 581 "won't apply" refusal has the same gap. A wording for `--stop` alone would need `_put_back()` to know its caller.
See .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-30] [bug] a put-back's unlink can follow a symlinked parent out of the worktree, and tracebacks on a path that became a directory

Found by the review of 634-put-back-keeps-a-stopped-rounds-edits. Filed when 634-put-back-keeps-a-stopped-rounds-edits landed, from its look D3: plugins/factory/scripts/train.py `_clear()` and `_give_back()`. `unlink` can follow a symlinked parent and delete outside the worktree. It raises a traceback instead of returning a `why` when a path has become a directory. The reviewer rates the symlink case Low, since a builder able to set it up can already run any shell command. `put_back_from` still names the tree, so no edit is lost.
See .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/decisions.md in its commit.

Severity: low
Paths: plugins/factory/scripts/train.py
