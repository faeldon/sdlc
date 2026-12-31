I'm putting 795 first and 794 last, the reverse of the current order. Neither change depends on the other.

- **Both overlap each other.** They share `docs/FEATURES.md`, `docs/REFERENCE.md`, `scripts/sdlc.py` and `skills/setup/drafts.md`, so the "overlapped goes first" rule doesn't settle the order.
- **The size and risk rules point opposite ways.** 795 is the larger change (+469 -30), but it touches no sensitive paths. 794 is smaller (+184 -64), but it edits two sensitive paths: `scripts/land_change.py` and `scripts/trackers/github.py`.
- **Risk decides it.** If the tip goes red at 794's sensitive landing or GitHub code, or a review puts 794 back, 795 is below it and stays stacked and gated as it is. In the current order, putting 794 back would also re-stack and re-gate 795.

RULING: ORDER 795-guide-file-names-the-process, 794-setup-names-the-repo-it-changes-on-github
WHY: neither depends on the other and they overlap each other, so the risky one goes last: 794 edits sensitive paths (scripts/land_change.py, scripts/trackers/github.py) and 795 edits none, so a red tip or put-back at 794 leaves 795 stacked below it untouched
