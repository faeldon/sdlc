# Decisions

- [x] D1 (builder round 1, default): Put the `run_in_background` sentence for `cases` and `accept` in the land skill, because they run there, not in the build skill. Going ahead with that unless told otherwise. → settled by the approver: the intent's Approach asks for the sentence "where `cases` and `accept` run", and they run in `plugins/factory/skills/land/SKILL.md` (lines 104–111 and 172–178), not in the build skill. `plan.md` and `notes.md` record this, and both round 2 behaviour and docs reviews accept it.
  - OPTION: land skill — the sentence sits on the steps that actually run them; the build skill says nothing about them
  - OPTION: build skill only — matches the Approach's wording, but it would describe steps the build skill never runs
  - WHY: the bug report names `cases` and `accept` as multi-minute steps, and only the land skill runs them
