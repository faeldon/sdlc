CALL: 1 plan 794-setup-names-the-repo-it-changes-on-github
FAILURE: none
RULING: ORDER 795-guide-file-names-the-process, 794-setup-names-the-repo-it-changes-on-github
WHY: neither depends on the other and they overlap each other, so the risky one goes last: 794 edits sensitive paths (scripts/land_change.py, scripts/trackers/github.py) and 795 edits none, so a red tip or put-back at 794 leaves 795 stacked below it untouched
OUTCOME: acted
