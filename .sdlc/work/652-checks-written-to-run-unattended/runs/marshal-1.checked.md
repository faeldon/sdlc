CALL: 1 plan 652-checks-written-to-run-unattended
FAILURE: none
RULING: ORDER 654-session-starts-written-whole, 652-checks-written-to-run-unattended, 653-chromium-on-the-browser-shard
WHY: 654 is small and overlaps 652 in factory.py, so it goes first; the larger 652 stacks on it; 653 overlaps neither but touches the sensitive gate workflow and remote_gate.py, so it goes last.
OUTCOME: acted
