
Open questions resolved:
- **Where the key lives:** `[land] probe` in `.sdlc/factory.toml`. `_land()` already reads `[land]` from the base branch alone, `[ui] serve`/`shoot` already put host commands in `factory.toml`, and core would otherwise need a key only the factory reads.
- **What it is given, and how often:** `{checkout}` and `{base}`, as `[cases] scope` gets (`_host_scope()`), once per change. `land_signals()` builds signals per change, and `leave one out` acts on one change.
- **How its answer is read:** exit 0 with a last line of `SDLC-PROBE: pass` or `SDLC-PROBE: refuse: <reason>`. Anything else is unread, with why. This follows the cases run's "trusted for its last line alone" and the factory's `SDLC-BUSY-*` lines.
- **Where it runs:** from a fresh checkout of the base branch's tip, with the change's worktree passed as `{checkout}`, so the change can't edit its own probe (the 325 reasoning). It is not run in the worktree, and not on a merged tree.
- **The intent's claim about autopilot:** wrong today. Autopilot holds only `cases` and `person` signals and weighs the rest against its risk budget (`autopilot.land_batch()`). R10 adds `probe` to the holds so the Outcome holds under autopilot too.

Left for the person:
- **Approving the contract change.** This makes `land-check`'s probe a fourth place the factory runs a host's command, and a second host command run with no prompt (after `[cases] scope`). Saying yes widens AGENTS.md's stated contract (R13). Saying no means the probe can only run behind its own prompt, which autopilot could never pass.
- **The timeout:** fixed at 60 s, as for `[cases] scope`. A host whose data check takes longer would get `didn't read: timed out` every time. Making it configurable (`[land] probe_timeout`) is a small addition, but the intent didn't ask for it.
- **Autopilot holding on an unread probe:** the spec holds a change whether the probe refused it or simply didn't answer, which honours "never a silent pass". Holding only on a refusal would let a broken probe cost autopilot one risk point and land anyway.
- **Nits:** the intent names none, so the Requirements section carries no `Nits taken in:` line.
