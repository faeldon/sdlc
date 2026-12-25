# 571-builder-check-runs-remote-first — entries

## [2026-12-25-19] [idea] Check whether a remote-taken round gate's `Changed:` digest matches the landing's paths for hosts that set `land_rest`

Left undone by 571-builder-check-runs-remote-first, carried forward when it landed: A round attempt taken from a remote `check` carries the `Changed:` digest of the paths the remote was told before the builder's report existed, so a landing's own changed paths (which hold `build/round-N.md`) won't match it and `land_rest_for()` runs the full `check` instead. That is safe, and this repo sets no `land_rest`. Not checked: whether a gate's own round attempt fares any better once reviews are written after it. Worth a look for a host that sets `land_rest`.
See .sdlc/work/571-builder-check-runs-remote-first/notes.md in its commit.
Raised 2026-12-25.
