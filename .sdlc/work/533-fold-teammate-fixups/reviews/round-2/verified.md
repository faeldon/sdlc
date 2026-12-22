- KEPT: security: C1: scripts/closing.py:2424: the `.sdlc/work/` refusal (R6) misses a fixup that replaces the folder's parent under another spelling, such as a `.SDLC` symlink. It must refuse when either casefolded path contains the other, say the path replaces or touches the work folder, and add a symlink case asserting that an ignored file under `.sdlc/reports/` survives

## Notes

- **Code:** line 2424 tests only `f"{p.casefold()}/".startswith(f"{rel.casefold()}/")`. For `p = ".SDLC"` that is `".sdlc/".startswith(".sdlc/work/")`, which is false, so the path goes into `c.fold`. R6 says a fixup that touches the register or a change's folder is refused. Replacing their parent does that.
- **Tests and checks:** the parameters of `test_a_fixup_under_the_work_folder_is_refused` cover only paths below `.sdlc/work/`, in other spellings too. None covers a parent of it.
- **The data loss:** I didn't reproduce it, since that needs a scratch repo and I write nothing. The round 2 security review reports reproducing it through close, and `core.ignorecase` is `true` in this checkout. The missed refusal follows from the code alone. A run of the new symlink case would confirm the deletion.
- **The fix:** the two-way prefix test also refuses a plain file or symlink at `.sdlc`. It still allows `.sdlc/config.toml` and names like `.sdlc/workshop.md`, because of the trailing slashes.
- **Gate:** `build/round-2.gate.md` says `GATE: PASS`, exit 0, scope `round`. The part I read shows no test count.
- **What I ran:** only reads (`git status`, `git diff --stat`, `grep`, `sed`, `cat`). I ran no tests.
