VERDICT: PASS

The rework made the kept change. `docs/REFERENCE.md` now reads "…and, with no such reason, no decision line at all in its ledger and not every `D<n>` its `- ESCALATED: D<n>:` reasons name answered (ticked, `→ decided:`), `read the escalation`…". The exception is now one condition, and the action stays attached to it.

I raised nothing new. I checked the settled `none` finding notes at `docs/REFERENCE.md:2444` and `plugins/factory/README.md:861`. Both are present and match the diff.

## Notes
- NIT: docs/REFERENCE.md:1028: the `refs` field read by `needs_of()` could be named once in REFERENCE.md, but it's internal. {docs S low}
- NIT: plugins/factory/README.md:865: the added clause leaves the line well over the file's wrapped width, so the paragraph should be reflowed. {docs S low}
- Done well: the exception for answered escalations is worded as a single condition. The `none` finding behaviour is described in both the host-facing and the factory docs.
- Read: `git diff` and `git status` in the worktree (REFERENCE.md and the factory README changed), and the `Docs:` list's changed passages. I did not re-read `intent.md`, `spec.md` or `plan.md`, or the round-3 `decisions.md`, so I don't know whether the spec says anything further about these docs. I ran no commands.
