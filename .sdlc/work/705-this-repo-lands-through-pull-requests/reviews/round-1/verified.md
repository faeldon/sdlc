- KEPT: docs: C1: docs/CONTRIBUTING.md:43: close fast-forwarding `main` stops being true once this repo sets `land = "pr"`, which is what this change does. The `.sdlc/config.toml` edit is already in the diff.
- KEPT: docs: C2: .sdlc/SDLC.md:110: same wording, and the intent's Affected section names this file. The untouched flag doesn't apply, because the change itself makes the line stale.

## Notes
I read both lines and `git status`; I ran no tests. Neither doc file has been edited yet, and `.sdlc/config.toml` is the only modified tracked file. I'm assuming the config edit sets `land = "pr"`. I didn't open the diff to confirm that. If it doesn't, C1 and C2 would be wrong to keep.
