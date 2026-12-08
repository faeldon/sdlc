VERDICT: PASS

## Notes

No nits.

**Kept change:** it was made.
- `"--from"` is in `GREP_REFUSED_LONG`.
- The comment above the set and the refusal message both now cover reading file names from a file.
- `READ_ONLY_REFUSALS` has `ugrep --from=names.txt keep` and `cat names.txt | ugrep --from=- keep`, plus the space-separated `--from names.txt` form.

**Done well:** the new comment says why `--from` is refused: it names files that the path rule never sees. The `read_only_command()` docstring points at `GREP_REFUSED_LONG` instead of listing its members, so adding `--from` didn't make it false.

**Docs:** the rework makes no doc line false. My search of `AGENTS.md`, `README.md`, `docs/` and `plugins/factory/README.md` found no mention of `ugrep`, the refused grep options or the refusal message. Their "read-only list" lines still hold, and no new doc line is needed.

**Read:**
- `git status`, `git diff`, `intent.md` and my round 1 review. This is a Tier 1 change, with no spec or plan.
- `AGENTS.md`, as given in the session context.
- Greps over the docs named above, and over the agents, skills, `guide/`, `templates/` and `defaults/`. I didn't reread each doc end to end.

I didn't run the gate or the tests.
