VERDICT: PASS

## Notes

No nits.

**Done well:**
- The `read_only_command()` docstring now states the new rule: each of `GREPS` refuses the symlink-following flags, except `ugrep`'s `-O`.
- The comment above `GREPS` gives the reason `ug` stays off the list and says that ugrep installed under the name `grep` is still refused. A reader can find both next to the code.

**Docs:** None of them lists which programs or grep flags the read-only list admits. `AGENTS.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`, `plugins/factory/README.md` and the factory skills only refer to "the read-only list", so those lines are still true. Adding `ugrep` doesn't need a new doc line, because the docstring covers it.

**D1:** It is still open in `decisions.md` (allow `ugrep` only, not `ug`). The diff follows that default, and no doc depends on which way it goes.

**Read:**
- `intent.md`, `decisions.md`, `git status` and `git diff`. This is a Tier 1 change, so there is no spec or plan.
- `AGENTS.md`, as given in the session context.
- Searched `README.md`, `docs/*.md` (including `CONTRIBUTING.md` and `REFERENCE.md`), `plugins/factory/README.md`, the factory skills and agents, and `guide/` for grep and read-only-list mentions. I read the matching lines and the factory README passages around them, not each doc end to end.

I didn't run the gate. `ugrep` isn't installed here, so I didn't check ugrep's own flag behaviour; no doc line makes a claim about it.
