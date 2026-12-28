CALL: 1 plan 647-tests-pass-by-the-code-alone
FAILURE: none
RULING: ORDER 648-checks-and-skips-read-what-they-say, 649-echoed-defaults-open-no-patch, 650-holds-wait-only-on-code-they-use, 647-tests-pass-by-the-code-alone
WHY: 648, 649 and 650 all overlap each other on scripts/run_records.py and plugins/factory/README.md, so they go first, smallest to largest. 647 overlaps nothing but edits plugins/factory/scripts/train.py, which is sensitive, so it goes last. No change depends on another.
OUTCOME: acted
