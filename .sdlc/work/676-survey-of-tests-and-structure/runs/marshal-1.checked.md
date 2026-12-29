CALL: 1 plan 676-survey-of-tests-and-structure
FAILURE: none
RULING: ORDER 678-status-count-line-always-shows, 677-docs-pass-lists-files-with-the-diff, 676-survey-of-tests-and-structure
WHY: all three overlap on scripts/sdlc.py and none depends on another, so the two small single-file changes (678 at +41, 677 at +84) stack first and 676 (+828 over 14 files including docs, skills, retro.py and indicators.py) goes last, where a conflict or patch round can't hold up the others
OUTCOME: acted
