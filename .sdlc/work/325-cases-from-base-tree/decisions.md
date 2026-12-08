# Decisions

- [x] D1 (builder round 1, default): Tell hosts about `{checkout}` with a changelog line at release, and no `.sdlc/deprecations.toml` entry. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: changelog line only — no key is renamed or dropped, and a host without `{checkout}` sees why in its unread scope; a host that skips the release notes only finds out at its next ship
  - OPTION: a deprecations entry as well — `drift` and setup would point at it; but it isn't a retired key or a shim, so it doesn't fit that file
  - WHY: the spec's *Contracts touched* leaves `RETIRED_KEYS` and `breaking` alone, and the failure is loud, never an empty scope
- [x] D2 (builder round 1, default): A runner that needs installed dependencies fails in the bare base tree, reads unread with its own quoted words, and REFERENCE says to use only what's on `PATH`. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: accept it and document it — no host command runs unprompted beyond the scope itself; a runner with dependencies must install them elsewhere
  - OPTION: run `[commands] worktree_setup` in the tree — runners work as they are; it costs time on every `preflight` and is a second host command with no prompt
  - OPTION: a placeholder for an environment the host names — flexible; more contract to keep
  - WHY: the spec's design takes this route, and it fails loudly
- [x] D3 (builder round 1, default): `preflight` (a read-only command) making and then removing a temp folder outside the repo is still read-only. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: acceptable — nothing in the repo, an index, the common dir or the register is written; the eval's `e-*` workspaces already live in the same temp dir
  - OPTION: not acceptable — the scope leaves `preflight`, and ship and the landing call `cases <NNN>` behind their prompts; a bigger change than the intent asks for
  - WHY: the spec's *Contracts touched* leaves this as the one open policy question
