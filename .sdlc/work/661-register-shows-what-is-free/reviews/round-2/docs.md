VERDICT: PASS

The kept ux change was made. `scripts/board.html:1350` now says "nothing free to start: All shows what holds each open seed" when open seeds exist and all are held. It keeps "no open seeds" for an empty register. `tests/test_board.py` covers both cases. `docs/REFERENCE.md` describes the same behaviour: when a change or a draft holds every open seed, the drawer says nothing is free to start and points to `All`.

## Notes
- NIT: docs/REFERENCE.md:1905-1917: The Seeds-button paragraph is still one run-on block. It now spans the filters, per-seed rows and `Waiting`. Its Seeds-button sentence is also long, and a hard-wrapped line breaks after "under `All`, a". Splitting it into two or three sentences would help. {docs S low}
- NIT: docs/REFERENCE.md:1907-1909: The line is hard-wrapped unevenly: the "Not taken … the count the same" parenthetical runs past the usual width and is awkward to read. {docs S low}
- Done well: the filter order, the "holds until the page reloads" rule, and the held-seed row (`held by`, nothing to copy) are documented accurately and match the code.
- I read `docs/REFERENCE.md`'s diff, and the `scripts/board.html` and `tests/test_board.py` strings, using grep and `git diff`. I did not read AGENTS.md, README.md or CONTRIBUTING.md line by line. This change touches the board drawer, which they mention only by pointer. I did not run any commands.
