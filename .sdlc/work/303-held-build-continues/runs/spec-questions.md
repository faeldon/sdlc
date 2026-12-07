
Resolved:

- **Who starts a released build, the landing or the supervisor?** The supervisor, through a background `hold <NNN> --wait`, as it already waits out a park (`parking.cmd_park()`). The landing only reports. The land skill's `allowed-tools` grant no `agent`, `fresh` or `stage`, the loop runs only `RUN_STEPS`, and the intent keeps the train unchanged. With no supervisor left waiting, `/sdlc-factory:build NNN` takes the same path and asks no question.
- **How "the factory config or gate changed" is detected.** By R2's digest of the run's fields, read from the base branch as `cmd_start()` and `cmd_seed_start()` already read them, recorded on `RUN:` and compared at release.
- **How a hold made before this change is read.** As plain, because it has no `APPROVES:` line, so it asks again (R4).
- **How "dropped rather than landed" is told.** By `dep_states()`'s `dropped` state, already the rule `waits_on()` and `cmd_hold()` use.
- **Whether a released Tier 2 with no spec builds.** No. Its approval is `spec`: the spec-writer runs, and the draft is shown and asked as today.

Left for you:

- **Order against 302.** 302 (`hold-by-overlap-degree`, open, `depends_on: [301]`) also rewrites `held_question()`, the build skill's hold paragraph and the same tests. Setting `depends_on: [302]` means this waits for 301 and 302 but rebases onto them cleanly. Leaving it empty lets them land in either order, and the train's resolver merges the conflict. Also with 302: when a small overlap moves the hold to a typed answer, should the typed one be the approving `yes, build once …` (this draft's default) or the plain one?
- **Should `hold --wait` have a bound?** This draft has none: it ends when the waits do, or when the session ends, and a rerun picks it up. A bound (say a day) would end stray background tasks sooner, but would also need a rerun to keep waiting.
- **Should an edit to the intent or spec during the wait stop the release?** This draft says no, since the person made the edit. Adding their hashes to the record would make any edit ask again.
- **Should AGENTS.md's factory paragraph name the hold as a deferred approval beside autopilot's?** This draft changes no policy text, since the yes still names the whole run and is spent once. One sentence there would keep that map true.
