I'm keeping the current order: 761 first, then 769. The two rules for this call pull in opposite directions here, so this came down to which concern matters more.

- **Overlaps:** the two changes overlap each other, in `plugins/factory/README.md`, `plugins/factory/scripts/factory.py` and `tests/test_prompts.py`. So the rule to put overlapped changes first doesn't pick either one.
- **Risk vs size:** 761 is the risky one, because it touches two sensitive paths, `landing.py` and `train.py`. 769 is the large one, at +2636 −45 against 761's +379 −41, and touches no sensitive path.
- **Why size wins:** a sensitive path only means the change carries a signal, and the person's yes to this batch already covers that. Size is what predicts a red gate or a patch round. 769's edits span `factory.py`, `run_state.py`, `run_records.py`, a new `trial.py` and many tests, so it is the more likely to fail. With 769 on top, a failure there doesn't hold 761's close. Stacked under 769 instead, 761 would wait on every round 769 needs.
- **Conflicts:** with the smaller change underneath, any conflict in the three shared files is resolved once, in 769's patch.

No change has become ready since the train began, so there is nothing to add.

RULING: CONTINUE
WHY: they overlap each other, so the overlap rule picks neither. 761 (+379, sensitive landing.py and train.py, which the person's yes covers) goes first, and the much larger 769 (+2636) goes on top, so a red gate or patch round there can't hold up 761's close
