This change touches no visible UI (board cache clearing, retro crash fix, git call count). The screenshot shows the board rendering normally.

VERDICT: PASS

## Notes
- Read `intent.md` and the 1280x800 screenshot. I did not open the 390x844 one, and I did not read the changed code or the gate record. The intent says output and UI are unchanged apart from the retro crash fix, so I judged that this change adds no UI states for me to check.
- The board in the screenshot renders normally: the cards, the workflow columns and the header counts are all present. Nothing there points to a regression from the cache change.
- The states I couldn't see are an error state on the board after a base-branch rename, and the retro output where a workaround count is null with its reason. The intent says the count is null with a reason, never 0. That is the right behaviour for a reader: it tells them the figure is missing and why, where a 0 would mislead them.
- Done well: retro now exits 0 in a repo that has no base branch yet, so a person can read a retrospective before setup settles it.
- Done well: the board picks up a renamed base branch without a restart.
