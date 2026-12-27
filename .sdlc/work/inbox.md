# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-27-29] [idea] Give `train --stop` its own refusal wording for left edits that won't apply

Left undone by 634-put-back-keeps-a-stopped-rounds-edits, carried forward when it landed: R6's refusal names `train --eject <NNN>` as the way on, and `--stop` reports the same words (as the spec asks), though a stopped train has no change left to eject: after a `--stop` the way on is to keep or discard the edits and reset the branch by hand. The 581 "won't apply" refusal has the same gap. A wording for `--stop` alone would need `_put_back()` to know its caller.
See .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-28-1] [idea] The evidence check informs the reviewers and never stops a build

The factory stops a builder report whose `## Evidence` citations the script can't match to a green run in the session's record, and a mend rewrites it. An audit of all 62 such stops found none that caught a false claim of success: 41 were true claims cited in a form the check couldn't read, 17 were the check misreading the record, 3 are unclear, and 1 was a stale line claiming a failure. Keep the record, drop the stop and the mend: the builder no longer cites commands, and the code and test reviewers and the approver read the record beside the report, so a claim it contradicts is their finding. "Shown, not said" becomes: proof is welcome, never required.
Theme: evidence
Raised 2026-12-28.

## [2026-12-28-3] [bug] A failed builder session loses a finished report

`agent --task build` files nothing when the builder's session exits non-zero or ends without its
final result line, even when its last reply is a complete round report: `_claude()` drops the
replies. `verdicts` then names `build` again, and `--task build` starts a fresh session instead of
resuming the failed one, so the round is paid for twice. Seen on 642: 45 minutes, $12.45, the
full round 1 report in its transcript, exit 1, no `build/round-1.md`. It should resume the failed
session once and ask it for its report again, as `mend` does for a reviewer's reply.

Severity: med
Paths: plugins/factory/scripts/factory.py
Theme: agents
