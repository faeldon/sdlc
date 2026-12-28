The order already fits the rule, so I'm keeping it as is.

- **Dependencies:** neither change depends on the other, so either could go first.
- **Size:** 664 is small (+83 −62) and 665 is large (+1401 −125). 665 adds pages of board, gate-queue and `sdlc.py` code on top of the same factory files.
- **Overlap:** they share five files: `docs/REFERENCE.md`, `plugins/factory/README.md`, `factory.py`, `machine_pool.py` and `tests/test_machine.py`. With 664 first, its small edit to those files goes down first, and any conflict lands on 665's larger diff. That diff has the context to resolve it.
- **Risk:** neither change touches a path on the sensitive list.
- **Nothing to add:** no change has become ready since the train began.

RULING: CONTINUE
WHY: no dependencies and no sensitive paths; the small 664 goes first and the large 665, which overlaps it in five files, goes last, which is already the order
