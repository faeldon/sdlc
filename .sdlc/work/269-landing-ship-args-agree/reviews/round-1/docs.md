VERDICT: PASS

The docs the diff touches are true, and I found nothing that needs a CHANGE.

- **`docs/CONTRIBUTING.md`, *When a change lands*:** the new sentence matches the code. `_sdlc(..., pinned=True)` sets `SDLC_OWN_SCRIPT=factory`, and `sdlc.py`'s `_own_script()` skips the handoff for any non-empty value. The `SDLC_OWN_SCRIPT=off` sentence before it still holds.
- **`plugins/factory/README.md`:** the landing's `ship` and `preflight` are pinned to the factory's own version, and close is left unpinned. The README says the same.
- **`AGENTS.md`:** the line that ship's commands run from a change's worktree to the change's own script is still true for hand ships. The factory paragraph ("`sdlc`'s own `ship` and `close` of its own version") is now more literally true. The diff does not touch `README.md` or `docs/REFERENCE.md`.

## Notes
- NIT: plugins/factory/README.md:~101: the new `The train stacks each change…` line was joined into one very long line, which breaks the file's wrap and makes the diff hard to read. {docs S low}
- Done well: CONTRIBUTING.md says both what the landing does and how to opt out ("ship it by hand"). Tests pin the pinned/unpinned split and the copy of the env variable's name.
- I read `AGENTS.md`, `docs/CONTRIBUTING.md`, the factory README, and `intent.md`. I also read the diff and `sdlc.py`'s `_own_script()` and `OWN_SCRIPT_ENV`. I grepped the docs for `SDLC_OWN_SCRIPT`. I did not open `README.md` or `docs/REFERENCE.md` in full. The diff touches no feature they describe, and the grep found no mention of the variable in either.
