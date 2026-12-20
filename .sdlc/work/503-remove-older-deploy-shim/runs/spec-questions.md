
**Resolved**

- **Should `status` and the board say anything special about an entry in a state they don't know, or show it as written?** Show it as written. The intent's Outcome already says so ("is shown as written"). The code shows that this needs no change: `deploys_of()` copies only known fields, never tries the lock for a non-`deploying` state, and gives the generic stopped line ending `sdlc.py deployed <NNN>` (`scripts/sdlc.py`, `deploy_line()` and `deploys_of()`). `status` lists it under Needs you, and the board shows `deploy · <state>` with `sdlc.py deployed <NNN>` as the way on. A special line would mean a new reader of the old states, itself a shim with a `remove_in`. It's under Alternatives rejected. If you want the wording anyway, that is an added requirement and a registry entry.
- **The notes' first, now-corrected worry that removal could run an old `pending` twice.** It can't: `_step_deploy()` (`scripts/closing.py`, around line 1730) runs only a `deploying` entry with no `started`. R5 pins it.

**Left for you**

- **Should the release notes tell a host to finish or clear an owed deploy (`sdlc.py deployed NNN`) before updating?** That's `/sdlc:release`'s call, outside this change. This repo has no `release.changelog`, so the notes are what `release --check` composes from the changes' intents and commits. Adding a line by hand at the release reaches any host still on 2.0.0 with an owed deploy open. Without it, such a host learns only from `status`, which still shows the entry and its way on, and from close's refusal.

**Design notes accounted for**

- Version choice (2.1.0 vs the proposed 3.0.0): not taken. It's the release's, named under Boundaries.
- Keep the shim one more release: under Alternatives rejected.
- No double deploy: R5.
- `_open_deploys()` still refuses: R6.
- What `deploys_of()`, `status` and the board show, and that nothing crashes: R3 and R4.
- `deployed` clears an old entry: R7.
- No migration: under Alternatives rejected.
- Release notes: left open, above.

The notes and the intent don't disagree anywhere. The notes name no image or file I couldn't read.

**Nits**

- The prompt offered no open nits, and the intent names none, so the spec has no `Nits taken in:` line.

**Assumptions checked in the code**

- `deprecations()` reads an all-comment file as `exists: true, shims: []`.
- `release --check` reads the registry from the main checkout, so its effect shows only after landing.
- No caller of `older_deploy()` exists besides `deploy_record()` and its test.
