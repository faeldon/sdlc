VERDICT: PASS

Both docs the diff made stale are already edited, and nothing else needs a CHANGE.

## Notes
- NIT: docs/REFERENCE.md:823: "in the text its commit holds … and in the working tree's" reads a little dense, but it is accurate. {docs S low}
- Done well: the two edits (REFERENCE.md ~820 and the factory README ~482) say what the scan now reads: the committed text, with a symlink's target as git stores it, and the working tree as well. They also keep the "only adds hits" guarantee, and they match the `pushed_leaks()` docstring.
- Not yet in the diff: the `issue_drop()` trust filter and the `_post_once()` change. `scripts/sdlc.py` and `register_github.py` are unmodified in this worktree, so I couldn't review them. REFERENCE.md:531 already says a drop's reason comes "from a comment only when an owner, member or collaborator wrote it". That is true once the `issue_drop()` filter lands. If it doesn't land, that line would then need rechecking.
- Docs I read: the `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` hits for the scan and drop wording, plus `plugins/factory/README.md`. I ran no commands beyond `git diff`, `git status`, `grep` and `sed`.
