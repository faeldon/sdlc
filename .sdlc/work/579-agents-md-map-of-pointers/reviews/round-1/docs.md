VERDICT: PASS

## Notes
- NIT: AGENTS.md:178-189: *Releasing* has a bare line number, `closing._release_pr() (534)`. It was there before this change, and line numbers go stale. {docs S low}
- I found no doc that is now false. This change rewrites only AGENTS.md's Architecture section and the docstrings it points at, and it changes no command, flag, key or path. `Stale lines` was empty.
- The cross-references into AGENTS.md still resolve:
  - `docs/CONTRIBUTING.md:304` cites *The factory*, which still says "copies of its parsing, pinned by tests".
  - `docs/CONTRIBUTING.md:458` cites *Invariants the tests enforce*, which is still there.
  - The `AGENTS.md` mentions in README.md and `docs/REFERENCE.md` name only the file, not a section.
- The Architecture block now runs from line 52 to 348, about 296 lines against a 400 cap. That matches the intent's goal of about 300.
- Details the map dropped were moved into the docstrings it points at, as the intent asked. I checked these:
  - the seed path's writes, in `cmd_open_seed`'s docstring
  - the deploy rules, in `_step_deploy`
  - the `Skill evals:` write before `land`'s WAIT
  - the setup commit's rules
  - the factory's install knowledge, in `factory_enabled`
- This is a good change because it keeps the pinned names the tests read (`git_env()`, the module paths, the caches) and moves the detail out rather than deleting it.
- I read AGENTS.md, the intent, and the grep hits for AGENTS.md in README.md, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. I also read the script and docstring diffs. I did not read the whole of REFERENCE.md or CONTRIBUTING.md. I ran nothing beyond `git` and `grep`.
