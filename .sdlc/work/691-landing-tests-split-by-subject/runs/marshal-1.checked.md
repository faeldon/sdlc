CALL: 1 plan 691-landing-tests-split-by-subject
FAILURE: none
RULING: ORDER 739-a-held-entry-whose-id-is-taken-lands-once, 691-landing-tests-split-by-subject
WHY: no overlaps or dependencies; 691 is the much larger change (an ~18k-line test reorganisation), so it goes last, letting the small, self-contained 739 close beneath it
OUTCOME: acted
