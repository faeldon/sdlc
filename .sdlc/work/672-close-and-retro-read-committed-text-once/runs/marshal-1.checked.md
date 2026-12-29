CALL: 1 plan 672-close-and-retro-read-committed-text-once
FAILURE: none
RULING: ORDER 673-tidy-after-in-process-tests, 672-close-and-retro-read-committed-text-once
WHY: the two share scripts/sdlc.py and neither depends on the other, so the small, non-sensitive 673 goes first and the large 672, which edits the sensitive scripts/closing.py, goes last
OUTCOME: acted
