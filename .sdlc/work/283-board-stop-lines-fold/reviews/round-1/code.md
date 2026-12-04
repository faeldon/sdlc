VERDICT: PASS

I found nothing that needs rework.

## Notes
- Requirements: the intent's four outcomes are each in the diff. Early-stop lines are neutral `state` lines, and more than one folds. A card's problems go through the same fold. The fixtures hold a stopped-early card (014) and a long-problem card (011). Tests pin which lines are red and that both folds open.
- D1 and D2 are open defaults, and the diff follows them. A single early-stop reason draws one line in full with no fold. `fix:` needs are counted on the page, and `needs_of()` is unchanged.
- The `fix:` needs are matched by exact string (`fix: ${p}`). The browser test pins this for 011: its needs line is `fix its 2 problems`.
- NIT: tests/test_board.py:1973: the source-regex assertions on `card()` break on any harmless rewrite of that line. The browser tests already cover the behaviour. {tests S low}
- Done well: `fold()` now takes a key, so one card can hold two folds without clashing. `data-fold` keeps each fold open across a poll. Every node is still built with `h()` and `textContent`.
- Ran: no tests. I read `build/round-1.gate.md`, which says PASS.
