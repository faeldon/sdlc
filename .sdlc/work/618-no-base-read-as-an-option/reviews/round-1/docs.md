VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:329: The new text covers `git.base`. It says nothing about a spike's `state.json` `base` now being read only if it is a full object id. That is internal behaviour with no host-facing contract, so no line is needed. {docs S low}
- Done well: the REFERENCE.md *`git.base`* paragraph states the new `refused: <why>` source, that a refused value is never replaced by the detected one, and what `config` and the other commands do. It matches `_resolve_trunk()`, `_base_name_refusal()` and `trunk_refusal()` in the diff.
- Read: the `intent.md`, the full diff, and AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I grepped those docs, the factory README and the factory skills for `base_source` and the spike state, and found no other stale line. I ran no gate.
