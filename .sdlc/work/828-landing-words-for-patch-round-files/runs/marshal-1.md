The five changes don't depend on each other, so I ordered them by size and risk, following the plan rule. I read only the sizes, paths and overlaps in the prompt, not the change folders.

- **840 goes first.** It is tiny (+10 -4), touches no sensitive path, and three of the others overlap its test files. Landing it first lets them stack on its small edits, so its small patch never has to rebase onto their large ones.
- **828 comes next.** It is small (+211 -50), but it edits two sensitive files, `landing.py` and `round_edits.py`.
- **835 follows.** It is medium-sized (+184 -42) and edits both `landing.py` and `train.py`.
- **831 is fourth.** It is larger (+438 -129) and edits both sensitive files too.
- **839 goes last.** It is the largest (+903 -159) and the riskiest: it edits `landing.py`, `train.py`, `factory.py` and `sdlc.py`, and overlaps every other change but one.

No change has become ready since the train began, so there is nothing to add.

RULING: ORDER 840-test-comments-and-survey-budget, 828-landing-words-for-patch-round-files, 835-landing-takes-only-what-was-asked, 831-notes-stop-holding-a-landing, 839-gate-records-hide-what-they-should
WHY: none depends on another, so the tiny non-sensitive change whose tests three others overlap goes first, then the rest by size and risk, smallest first (828, 835, 831), and 839 last as the largest and riskiest
