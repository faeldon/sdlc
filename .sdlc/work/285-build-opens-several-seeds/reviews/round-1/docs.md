Two CHANGEs: the factory README line 834 now says something false, and REFERENCE doesn't document the new `taken_by` key.

VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:834: It says `_run_check()` holds "the only places it runs a host's command". `open-seed` now also runs the base branch's `[commands] worktree_setup` (`_run_setup()`). AGENTS.md already carries the exception. Edit: after "`_run_check()`)" add "; but for `open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it, and never under autopilot (`_run_setup()`)".
- CHANGE: [context] docs/REFERENCE.md:655: It says `sdlc.py nits` gives each entry a `building` key. The diff adds a `taken_by` key to the same report: the open change that takes the nit on a `Nits taken in:` or held `Retire` line, else null. Edit: after "name or null", add "`nits` also gives each a `taken_by` key, the open change that takes it on a `Nits taken in:` line or a held `Retire` line, else null."

## Notes
- NIT: README.md:98: it covers `/sdlc:intent` batches only, with no pointer to build's multi-seed form. The factory README covers it. {docs S low}
- Done well: the AGENTS.md seed-path paragraph, the REFERENCE `worktree_setup` comment and the factory README seed paragraph all match the new behaviour. They say that setup runs only after the yes, and that a `;` batch still goes through `/sdlc:intent`.
- Read: the diff of AGENTS.md, REFERENCE.md, the factory README and `sdlc.py`, plus grep checks of README.md, REFERENCE.md and CONTRIBUTING.md. I did not read build's SKILL.md or `factory.py` in full, so a claim there that I haven't checked could still be wrong.
