VERDICT: PASS

The hardening is already covered in the docs. REFERENCE.md says "Only a comment by the repo's owner, a member or a collaborator is read". `register_github.py`'s docstring (line 21) now states that a retired or moved mark is read only from a member. I found no new CHANGE.

## Notes
- NIT: README.md:127: the register is described only as `.sdlc/work/inbox.md`. A reader on the GitHub tracker gets no pointer to `[register] backend = "issues"` in `docs/REFERENCE.md`. One short clause would do. {docs S low}
- Done well: REFERENCE.md's table and trust paragraph match the code's behaviour. The CONTRIBUTING.md module table and the AGENTS.md register paragraph both point to the module's docstring rather than repeating it.
- Read: AGENTS.md, README.md, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` (the register sections). I also read `git status`, grepped the diff, and read the `register_github.py` docstring and its retired/moved handling. I didn't read the full diff of `register_github.py`. I checked the docs against its documented trust rule and not line by line.
