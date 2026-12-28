VERDICT: PASS

No doc says something false after this diff, and nothing the diff adds is missing from the docs.

## Notes
- The `docs/REFERENCE.md` *github* tracker bullet now says close refuses when `gh` or a github.com remote is missing, and that a rerun lands the change archived. It matches `_close_target()`.
- The `skills/close/SKILL.md` text now keeps `archive.kept_because` for target `none` only. It also names the `archive:` refusal and its fix.
- I searched `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for the old claim that an unreachable GitHub is a fine answer. I found nothing stale. `docs/REFERENCE.md:2215` already says `new` refuses when GitHub can't be reached, which is consistent.
- `AGENTS.md`'s *Closing* paragraph doesn't mention this case, and nothing in it is now false.
- I read `intent.md`, the diff of `docs/REFERENCE.md`, `scripts/closing.py` and `skills/close/SKILL.md`, and the four docs the prompt named (by grep for the old claim). I did not read the test diffs or run anything.
- NIT: `docs/REFERENCE.md:2239`: the refusal text says "gh is on this process's PATH", and the doc doesn't name that cause. This is optional. {docs S low}
