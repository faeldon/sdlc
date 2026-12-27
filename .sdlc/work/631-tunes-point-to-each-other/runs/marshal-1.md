I put 633 first and 631 second. The two changes touch no paths in common, neither depends on the other, and neither edits a sensitive path, so size is the only thing that decides the order.

- **633** is small (+18 −2) and touches only the idea case's files and `tests/test_evals.py`.
- **631** is much larger (+233 −25) and spans `factory.py`, `tuning.py`, two skills and the docs.

Putting the small change first means it isn't held up if 631 needs a patch round. No change has become ready since the train began, so there's nothing to add.

RULING: ORDER 633-idea-case-passes-its-own-endings, 631-tunes-point-to-each-other
WHY: no overlaps, no dependencies and no sensitive paths, so the small change (633, +18 −2) goes first and the large one (631, +233 −25) last
