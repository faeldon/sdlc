VERDICT: PASS

## Notes
- This round's fix changes only `tests/test_land.py`, and no doc claim depends on it.
- The change's earlier edits to `AGENTS.md` and `plugins/factory/README.md` already agree with each other. Both drop the old-rules fallback (`read_evidence()`, `is_read()`) and say that a reply with no record the script can trust fails its evidence. Both name `runs/unrecorded` and `unrecorded()`. A grep of `docs`, `README.md`, `AGENTS.md` and the factory README finds no remaining `is_read` or `read_evidence` mention.
- `docs/REFERENCE.md:925` describes ship's own `findings.md` evidence, which is a separate path from the factory's agent record. This diff doesn't touch it, so it is still true.
- Done well: the docs were updated in the same change as the code that removed the fallback.
- Read: `AGENTS.md` and the diffs of `AGENTS.md` and `plugins/factory/README.md`. I also read `docs/REFERENCE.md` lines 915–932, `build/land-3.md` and the diff stat. I ran only `git diff` and `grep`. I did not read `README.md` or `docs/CONTRIBUTING.md` in full. This round's diff touches neither, so nothing there could have gone false.
