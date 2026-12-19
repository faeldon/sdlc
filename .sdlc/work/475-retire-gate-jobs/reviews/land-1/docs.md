VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1281: the edit left the "A hand gate that finds too few slots free…" sentence on the same long line as the changed text. It is correct as it stands, so this only affects how the line reads. {docs S low}
- Done well: every place that named `gate_jobs` as read or deprecated now says it is no longer read and that `[machine] slots` replaces it. That covers AGENTS.md (factory section), REFERENCE.md (the machine share, the drift entry and the hand gate) and the factory README and MACHINE.md. The "slot 0, the one gate turn" wording matches the removal of the turn count. The drift text names `REMOVED_KEYS` where it used to name `DEPRECATED_KEYS`.
- Read: AGENTS.md, docs/REFERENCE.md and the diff's changes to them. I grepped the four context docs, the factory README and MACHINE.md for leftover `gate_jobs`, `DEPRECATED_KEYS` and "gate turns". The only remaining mentions are the correct "no longer read" ones. I didn't read README.md or docs/CONTRIBUTING.md in full, and the diff doesn't change them. I didn't diff the factory README or MACHINE.md in detail. A grep across all four context docs found no stale `gate_jobs` text.
