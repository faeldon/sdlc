I'd stack 675 first and 674 on top of it.

- **Overlap:** the two changes share one file, `docs/REFERENCE.md`, and neither depends on the other. Since each overlaps the other, the "overlapped change goes first" rule doesn't settle the order, so size and risk decide it.
- **675 is the smaller change:** +480 −131, all on the board, the status skill, one area of `sdlc.py` and their tests.
- **674 is the larger, riskier one:** +1359 −91, and it also changes this repo's own `.sdlc/config.toml`, `.sdlc/setup.json` and `AGENTS.md`, beside the retrospective code.
- **Effect of the order:** with 674 on top, any clash in `docs/REFERENCE.md` gets fixed in 674's patch, and 675 is held up the least.
- **Nothing to add:** no change has become ready since the train began.

RULING: ORDER 675-seed-filters-say-where-each-seed-is, 674-retro-figures-name-code-and-keep-test-time
WHY: no dependencies either way and the only shared file is docs/REFERENCE.md, so the smaller 675 (+480 −131) stacks first and the larger 674 (+1359 −91, which also changes the repo's own config, setup record and AGENTS.md) goes last, taking any REFERENCE.md clash on its own patch
