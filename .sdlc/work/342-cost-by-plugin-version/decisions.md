# Decisions

- [x] D1 (code round 1, default): The intent assumes `Sdlc-Runtime` names the version each change ran on, but it names only the version at close, so its "never under a version it only partly ran on" can't be met from recorded data. Split by the version at close and say so? Assuming yes. → decided: the assumed default, confirmed
  - OPTION: split by version at close, labelled as such — works on all the history there is and stays Tier 1; a change that spanned a release is credited to the later version
  - OPTION: also record every plugin version a change's runs used, in a later change — meets the intent's outcome; it extends the metrics trailer contract, only helps changes closed afterwards, and needs a per-run record that `runs/costs.jsonl` doesn't have today
  - OPTION: hold this change until that record exists — no table that can be misread; the retrospective's question stays unanswered for now
  - WHY: the split still answers most of the seed's question with no new contract, provided the report doesn't claim more than the data holds
- [x] D2 (docs round 1, default): The intent says a change that ran on more than one plugin version is counted as `mixed`, never under a version it only partly ran on, but the history records only the version at close. Keep the split by closing version and say so in REFERENCE.md and `_plugin_version()`'s docstring? → decided: the assumed default, confirmed
  - OPTION: Keep the split by version at close and document it (recommended) — no change to the trailer's contract, and it works on history already closed. A change that spanned an upgrade is credited to the later version, which can blur the comparison the split is for.
  - OPTION: Record every version a change ran on, in a follow-up change — meets the intent for changes closed afterwards. It needs a new source for the versions and touches the `Sdlc-Runtime` contract, and older history stays version-at-close.
  - WHY: The intent assumes `plugin=` can name several versions, and `runtime_trailer()` is given only one.
