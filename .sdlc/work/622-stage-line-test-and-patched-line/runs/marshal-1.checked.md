CALL: 1 plan 622-stage-line-test-and-patched-line
FAILURE: none
RULING: ORDER 624-agent-sessions-weighed, 622-stage-line-test-and-patched-line, 623-newest-notes-and-ready-at-begin
WHY: no overlaps or dependencies, so 624 (small, docs only, no sensitive paths) goes first, then 622 (one sensitive path), and 623 last as the largest with two sensitive paths
OUTCOME: acted
