
Nits: I took in both nits the intent names, 2026-12-18-22 (R13) and 2026-12-18-23 (R14). Both are
on the Requirements section's `Nits taken in:` line. The prompt offered no other open nit, so none
was left.

Answered from the code:
- **Does the signal fire on any change that edits a close key, or only when a later change in the
  batch closes after it?** Any change. Close reads `archive.target`, `archive.command` and
  `git.push` from the main checkout's live config as it starts (`closing.py` `_close_target()`
  line 1186, `_push_plan()` line 1350). So a change's own edit already governs its own close on a
  rerun past its merge, and in this repo's `_handoff()`. It also governs every later batch, not
  only the rest of its own. "Only when a later change follows" would miss both.
- **Is `git.push` a host command for this?** Yes. Each close reads it from the main checkout at
  the time, so an earlier change in the batch can turn pushing on for the later closes. The
  question's "pushed as git.push says" doesn't say whose `git.push`. `archive.target` is in the
  list for the same reason: with `git.push` unset, the github target turns pushing on
  (`_resolve_docs()`).
- **`archive.command` is read live, not through `_config_at()`. Should close read it the way it
  reads the deploy?** Not in this change. The intent's Constraints keep close reading its host
  commands as it does now, so naming the command is the fix here. Making close read `archive.*`
  and `git.push` through `_config_at()` would change `closing.py`'s contract, and is a seed of its
  own if wanted.

Left for you:
- **Should `land --close` also check, before each close, that the config it will close under is
  what the yes was shown?**
  - Yes: it also covers the base moving mid-train, and a landing fix or the resolver editing
    `.sdlc/config.toml` after the yes. The cost is a new train stop, with its way off to clear on
    every path, plus a record of what the yes saw.
  - No (this spec's default): a mid-train edit is already reviewed again (fix, resolver) or comes
    from the base, whose own landing was asked.
- **Should the base's own cleanup be a signal, like the deploy?**
  - Yes: no batch on a host with `close_cleanup_runs = true` ever lands `by=auto`, so the person
    always sees it.
  - No (this spec's default, and the intent's "name it"): a clear batch still runs the cleanup
    unseen, as it has since before 448.
- **Should `release.remote` be a close key?** It decides where close's push goes, and the intent's
  list leaves it out. Adding it is one more entry in `CLOSE_KEYS` and one more assertion. Leaving
  it out means a change that points the remote somewhere else lands with no signal.
