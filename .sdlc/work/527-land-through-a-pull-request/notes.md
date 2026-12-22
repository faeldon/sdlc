# Notes

- [x] The pull request's body is the intent, and GitHub reads its closing keywords there as in a → nit: 2026-12-22-19
  commit: an intent whose prose says "fixes #12" closes that issue on the merge, whatever its
  `closes:` line says. Quoting such words in the body would stop it.
- [x] `sdlc.py pr-check` is a command a person runs. `/sdlc:setup` could offer it, and could say → seed: 2026-12-22-20
  `[git] land` exists, once somebody has switched a repo with it.
- [x] The branch a change was proposed on stays on the remote after the merge unless the repo deletes → nit: 2026-12-22-21
  merged branches itself. `pr-check` could advise that setting too.
