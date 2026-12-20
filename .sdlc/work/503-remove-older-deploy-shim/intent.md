---
id: 503
slug: remove-older-deploy-shim
tier: 2
impact: none
stage: shipped
created: 2026-12-21
opened: 2026-12-20T16:47Z
updated: 2026-12-21
shipped: 2026-12-21
idea:
depends_on:
serves: [O5]
origin: self
---

# 503 — Remove the older-deploy-record shim

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`/sdlc:release 2.1.0` refuses: `shim older-deploy-record is due by 2.1.0: remove it first`.
`.sdlc/deprecations.toml` gives the shim `remove_in = "2.1.0"`, and `_release_refusals()` refuses
any version at or past it while the shim is still there. The shim is `older_deploy()` in
`scripts/sdlc.py`. 488 added it so that `deploy_record()` reads an entry an earlier plugin wrote
(`pending`, `owed`, `failed`, with `deploy_command`, `steps` and so on) as one of the two states
488 keeps, `deploying` or `stopped`. Its test is
`tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped`, and
docs/REFERENCE.md says "An entry an earlier plugin wrote reads as one of the two states, an
unfinished one as already started."

No release carries 488 yet (v2.0.0 predates it), so the release this unblocks is the first to
read the new record. The shim will therefore never ship in a release. This was weighed at intent:
keeping the shim one more release was offered, and the person chose to remove it now. A host on
2.0.0 that still holds an old-format entry (a close that stopped or never finished its deploy)
reads it raw after the update. `_step_deploy()` runs a deploy only for an entry in state
`deploying`, so an old `pending` entry is never run again. It still blocks every other close
through `_open_deploys()`, and shows in `status` and on the board in its old state and fields
until the person runs `sdlc.py deployed NNN`.

## Outcome

- `older_deploy()` is gone from `scripts/sdlc.py`. `deploy_record()` returns each entry as written,
  and the comment above `DEPLOY_RECORD` no longer names it.
- Its test is gone from `tests/test_deploy.py`, and `.sdlc/deprecations.toml` holds no
  `older-deploy-record` entry.
- docs/REFERENCE.md no longer says an earlier plugin's entry reads as one of the two states. It
  says what an old entry does now: it blocks other closes, is shown as written, never runs, and
  `sdlc.py deployed NNN` clears it.
- `sdlc.py release --check` no longer refuses on the shim, so the next release can be cut.
- `./check.sh` is green.

- **Moves O5:** one shim and its test fewer for the plugin to carry.

## Adds or removes

Removes a function, its test and its deprecations entry, and corrects one doc paragraph. It adds
nothing.

## Affected

- **Area:** core's deploy record, read by close, `status` and the board.
- **Files & components:** `scripts/sdlc.py` (`older_deploy()`, `deploy_record()`, the
  `DEPLOY_RECORD` comment), `tests/test_deploy.py`, `.sdlc/deprecations.toml` and
  docs/REFERENCE.md's deploy paragraph.
- **Downstream:** close (`_step_deploy()`, `_open_deploys()`), `status`, the board and
  `sdlc.py deployed`, all reading the record in a host's git common dir. A host with an
  old-format entry is the one consumer whose view changes. It waits on no open change.
- **Contracts:** the deploy is run once, never retried (AGENTS.md, *Closing*); a shim lives until
  its `remove_in` (AGENTS.md, *Releasing*).

## Constraints

- A deploy is never run twice: an entry that isn't `deploying` with no `started` never runs, an
  old one included.
- An old entry must still block other closes, so `_open_deploys()` still refuses on any entry
  whatever its state.
- `status` and the board must not crash on an entry whose state they don't know.

## Open questions

- ~~Should `status` and the board say anything about an entry in a state they don't know (`pending`,
  `owed`, `failed`), such as "written by an earlier plugin: `sdlc.py deployed NNN` clears it", or
  show it as written?~~ Resolved: shown as written, by the generic stopped line that already ends
  `sdlc.py deployed NNN` (spec R3, R4); a special line would be a new shim.
- Should the release notes tell a host to finish or clear an owed deploy (`sdlc.py deployed NNN`)
  before updating?
