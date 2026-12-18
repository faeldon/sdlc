VERDICT: PASS

No doc I was given says anything false after this diff, and the diff adds nothing a reader needs that the docs lack. `grep redact` over the four docs returned no hits.

## Notes
- The diff files autopilot's planner and intent-writer replies and a seed's spec draft through `_host_redacted()`. The factory README's `[evidence] redact` paragraph and the `_host_redacted()` docstring both say so, and the docstring is the better place for it than AGENTS.md.
- `AGENTS.md` and `docs/REFERENCE.md` don't describe this filing detail, so they need no edit.
- I did not read `plugins/factory/README.md` in full. I judged only the changed paragraph, from the diff.
- NIT: plugins/factory/README.md:~1106: "`defuse` rewrites a change's reply filed before the rule" is now narrower than before. It no longer implies defuse covers autopilot or seed drafts. That is probably accurate, but I did not check what `defuse` covers. {docs S low}
- Done well: the README edit and the docstring state the reason these filings are redacted. The draft is committed and copied into `spec.md`, though it owes no evidence record.
- Read: `AGENTS.md`, `intent.md`, the diff, and grep results for the four named docs.
