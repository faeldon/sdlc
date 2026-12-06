- KEPT: behaviour: C1: plugins/factory/scripts/factory.py:9909: `seed`'s `id` is now a list, and `main()` passes it to `change_root`, whose `names_change` calls `ident.isdigit()` and fails on a list.
- KEPT: docs: C2: plugins/factory/README.md:834: it says `_run_check()` holds the only places that run a host's command, but `open-seed` now also runs `worktree_setup`.
- KEPT: docs: C3: docs/REFERENCE.md:655: it describes only the `building` key on `nits`, and the diff adds `taken_by`.

## Notes
I read code only and ran nothing.
- **C1:** `names_change` returns False before `isdigit` when the branch isn't a change branch. So the crash needs a checkout on a `NNN-slug` branch, which includes any open worktree, the normal case. `nargs="+"` on `seed` is at line 8774 and `main()` passes `args.id` straight to `change_root`. I didn't run the CLI to reproduce it.
- **C2 and C3:** I checked the README and REFERENCE.md text in the working tree. `taken_by` is in `scripts/sdlc.py`.
