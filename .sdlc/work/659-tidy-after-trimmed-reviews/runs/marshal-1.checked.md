CALL: 1 plan 659-tidy-after-trimmed-reviews
FAILURE: none
RULING: ORDER 659-tidy-after-trimmed-reviews, 661-register-shows-what-is-free, 663-manifests-say-what-ships, 662-checkout-v7-setup-uv-v10, 660-reports-reads-and-fixed-nits
WHY: 659 and 661 overlap the most and are moderate with nothing sensitive, so they go first; 663 and 662 overlap nothing and are small, though both touch sensitive paths (manifests, workflows), so they go in the middle; 660 is the largest (+672), edits the sensitive landing.py and overlaps 659 and 661 in factory.py and REFERENCE.md, so it goes last, where any patch round it needs re-stacks nothing above it
OUTCOME: acted
