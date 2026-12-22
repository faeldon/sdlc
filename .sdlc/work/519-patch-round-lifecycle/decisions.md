# Decisions

- [x] D1 (security round 1, finding): spec R5 treats an unreviewed patch round as covered once a later round is reviewed, but a patch round's reviewers are given only that round's own diff, from its `BASE-TREE` (`patch_round.py:539`). If round 1 is unreviewed and changes `a.py`, and round 2 is reviewed and changes only `b.py`, no reviewer is given `a.py`'s change and the landing says nothing. The build follows the spec, and `stage: test` already works this way (456 R17), so this is a gap in the rule, not in this build. → decided: seen at landing
