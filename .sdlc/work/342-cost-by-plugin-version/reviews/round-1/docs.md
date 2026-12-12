I'm checking the new REFERENCE.md text against how close actually records `plugin=`. It writes only the version running at close, so I'm writing that up as the review's main finding.

VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1682: the new text says `per_version` splits by "the plugin version each ran on", counts a change that ran on more than one as `mixed`, and never counts a change "under a version it only partly ran on". That is false. `Sdlc-Runtime` `plugin=` is only the version running when the change closed: `scripts/closing.py:541` passes `sdlc.plugin_version()` alone, and *Metrics* at docs/REFERENCE.md:2063 says "`plugin` is this plugin's version at close". So a change built on one version and closed on the next counts wholly under the closing one, and close never writes a line that would read as `mixed`. Edit the sentence to: "`per_version` splits the same changes by tier and then by the plugin version each was closed with, its `Sdlc-Runtime` `plugin=` (see *Metrics*), each group in `per_change`'s shape. That is the version at close alone, so a change that spanned an upgrade counts under the later one. A line naming more than one version, which close doesn't write, is `mixed`, and a change that recorded none is `unrecorded`."

- DECISION: [default] The intent says a change that ran on more than one plugin version is counted as `mixed`, never under a version it only partly ran on, but the history records only the version at close. Keep the split by closing version and say so in REFERENCE.md and `_plugin_version()`'s docstring?
  - OPTION: Keep the split by version at close and document it (recommended) — no change to the trailer's contract, and it works on history already closed. A change that spanned an upgrade is credited to the later version, which can blur the comparison the split is for.
  - OPTION: Record every version a change ran on, in a follow-up change — meets the intent for changes closed afterwards. It needs a new source for the versions and touches the `Sdlc-Runtime` contract, and older history stays version-at-close.
  - WHY: The intent assumes `plugin=` can name several versions, and `runtime_trailer()` is given only one.

## Notes

- NIT: docs/REFERENCE.md:1693: the edited paragraph's last lines are unevenly wrapped, with one far longer than the lines around it; rewrap it (and line 1684) {docs S low}

**Done well:** the new text sits in the `cost` paragraph next to `per_change`, and also covers the report's table and its fallback line. It documents `per_version` in one place without repeating it elsewhere.

**Read:** `intent.md`, the diff and `git status`, the builder's report and the start of the gate record. There is no `spec.md`, `plan.md` or `decisions.md` in the change folder.

**Docs:** I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for cost and runtime mentions, and read the relevant `REFERENCE.md` sections. The `AGENTS.md` text came with my instructions. I found nothing the diff makes false in the other three.

**Commands:** `git diff`, plus greps and `sed` reads of `scripts/metrics.py`, `scripts/closing.py` and `scripts/retro.py`. I didn't run the gate or any tests.
