I resolved `AGENTS.md`, the only conflicted file, and the two agents_md tests in `tests/test_feature_map.py` pass.

**What I kept from each side**
- **Main, with 582 stacked on it:** I kept main's version of the "Updates" paragraph in full. It is the condensed text that names `REGISTER_CACHE` and the five writes. 582's diff doesn't touch `AGENTS.md`, so nothing of 582's was involved.
- **561:** Its only real change to this paragraph was the added `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`) sentence. I appended that sentence to main's paragraph, before `REFERENCE.md, *After an update*.`
- **What 561 changed that I dropped:** Its other lines in that block only reflowed the old long text, which main had rewritten. I dropped them.

**Where it falls short:** Nothing from either spec was left out.

**Noticed and left alone:** Line 12 of `AGENTS.md` is 103 columns. It isn't in the Architecture section. Neither change touched it, and the 100-column test passes.

## Evidence

```
$ ! git grep -nE '^(<<<<<<<|>>>>>>>)' -- AGENTS.md
$ uv run --group dev pytest -q tests/test_feature_map.py -k agents_md
```
