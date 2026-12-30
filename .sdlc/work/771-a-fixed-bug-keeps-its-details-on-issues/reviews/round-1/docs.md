VERDICT: PASS

No doc now says something false, and the diff adds nothing a reader would need and couldn't find quickly.

## Notes
- NIT: docs/REFERENCE.md:~3845: the edit to the `Sdlc-Fixes:` paragraph leaves a short orphaned line break before "a bug" and "retired without a fix". The paragraph reads fine, but it could be reflowed. {docs S low}
- NIT: docs/REFERENCE.md: close's `fixes_unknown` report key is described only in `skills/close/SKILL.md` and `closing.fix_trailers`' docstring. REFERENCE.md has no list of close's report keys (`renumbered` isn't there either), so this is consistent with the existing pattern and needs no change. {docs S low}

Done well:
- REFERENCE.md covers both places the change shows. The `Sdlc-Fixes` paragraph now says where the details come from on issues. The retro `bugs` figure paragraph names `unknown_details` with its `count` and `why`, and says the affected figures are lower bounds.
- `skills/close/SKILL.md` and `skills/retro/SKILL.md` match the new report keys.
- The module docstring in `register_github.py` names the new reader `entries_of`.
- The trailer's format is unchanged, so no other doc is touched.

I read the diff, `intent.md`, and AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (by grep for `Sdlc-Fixes`, `unknown`, `fixes_unknown` and `renumbered`). I ran no commands beyond reading and grepping. One thing I didn't check: REFERENCE.md's retro section might say elsewhere that "register on issues" has no effect on `bugs`, which would now be stale. A grep for `unknown_details` found only the new line.
