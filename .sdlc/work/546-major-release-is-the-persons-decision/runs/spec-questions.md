
**Your call. The spec is drafted on the supervisor's leaning for each, which you haven't confirmed:**

1. **Does one `breaking` change alone make a release due?** Drafted as yes (R8), as `major` does today, so its warning reaches users soon. If no, it only counts towards `release.due_after_changes`, and could wait up to 14 days by default.
2. **Does `ship` refuse a new `impact: major`?** Drafted as refuse, naming `breaking` (R4). Accepting it as an alias saves a host one correction, but keeps two words for one thing.
3. **A key for hosts that want strict SemVer?** Drafted as no, until a host asks. Until then such a host names its majors with `--version`.
4. **Is a retrospective still due after a major release?** Drafted as yes (R9). There will be fewer majors, so in practice the two-release count will trigger most retrospectives.

**Resolved from the code:**

- **Can old records stop a change after the update?** Yes, if only history were handled. An approver's `IMPACT: major`, a train already begun, a saved autopilot state and a shipped, unclosed change would each have been misread or refused. R3 covers all four.
- **Can this change land while it renames the value it ships with?** Yes. The factory's landing runs `ship` pinned to the version already running, and shipping by hand uses the change's own script.
- **Why isn't the notes heading a Markdown `###`?** `git tag -a -m` strips lines starting with `#`, so the heading is bold text.
- **How does the template's new prompt reach hosts?** The intent says through `/sdlc:setup`. In fact the template is read from the plugin, so a host without its own copy gets it with the update. Only a host that overrides `direction.md` hears of it through setup.

**Nits:** I took both offered, 2026-12-23-18 (R18) and 2026-12-23-20 (R19). Each is cost S and in a file this design edits, though neither is about releases. `scripts/metrics.py` otherwise changes only in its docstring, so R18 is the easier one to drop. None was left.

**Design notes:** every decision in them is taken, including the optional guide line about the deprecations file. They don't disagree with the intent, and they name no image or file I couldn't read.

**Worth knowing:**

- The design touches files the intent's list doesn't name: `scripts/closing.py`, `scripts/run_records.py`, the approver's prompt, the root README, the two maps, and the `status` and `retro` skills.
- This repo's direction doc still says retiring `sdlc-factory:spec` would make the next major release. `release --check` will show that text until the next retrospective rewrites it. This change leaves it alone.
