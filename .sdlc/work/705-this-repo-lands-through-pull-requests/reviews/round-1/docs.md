VERDICT: CHANGES

- CHANGE: [context] docs/CONTRIBUTING.md:43: "a change reaches them when `/sdlc:close` fast-forwards `main`" is no longer true for every change here. With `land = "pr"`, close proposes the change, and the clone's `main` moves only after GitHub merges the pull request and a later close run pulls it in. A change landed with `yes, land it directly` still moves `main` at close. Edit to: "…so a change reaches them when `main` in the clone holds it: `/sdlc:close` fast-forwards it for a direct landing, or pulls it once the pull request has merged (`land = "pr"`), never while it is still in its worktree."
- CHANGE: [context] .sdlc/SDLC.md:110: "as soon as `/sdlc:close` fast-forwards `main`" has the same problem. `.sdlc/SDLC.md` is not in the prompt's doc list, but the intent's Affected section names it. Make the same edit: "as soon as the change is on `main` in the clone (close's direct landing, or its pull after the pull request merges)".

## Notes
- NIT: README.md:123: the host-facing line "fast-forwards `main`" is generic, since a host's `land` varies. It may still be worth a pointer to REFERENCE.md's *Landing through a pull request*. {docs S low}
- Done well: the diff is one config edit, and its comment records why `land` changed and when. AGENTS.md and REFERENCE.md describe the mechanism, not this repo's setting, so they stay true.
- Read: `intent.md`, the `git diff` and `git status`, and AGENTS.md. For docs/CONTRIBUTING.md, README.md and `.sdlc/SDLC.md` I read only the lines a grep for "fast-forward" and similar landing wording found, not the whole files. I did not open docs/REFERENCE.md. There was no spec or plan, because this is Tier 1. I ran no commands beyond git and grep.
