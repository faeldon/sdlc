VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1689: the new section says `checkout` works for a change waiting on its pull request, whose `Close` commit is at the tip of its branch (lines 1672-1677). With 533 now underneath, that isn't always so. A teammate may push a fix on top of the `Close` (*A teammate's commits*, a supported state). The tip's subject is then not `Close NNN-slug`, so `_checkout_commit()` reads the tip itself, finds no folder and refuses with `holds no .sdlc/work/NNN-slug/intent.md, so it isn't that change's branch`. Add a bullet under **Its limits**, after line 1689: "**A teammate's commits on top of the `Close` aren't read yet:** `checkout` refuses such a branch, saying it holds no `intent.md`, though it is the change's. Run `/sdlc:close <NNN>` on the machine that proposed it, which folds them in (*A teammate's commits*, above), then check it out."

## Notes

- NIT: docs/REFERENCE.md:381: status and the board are said to show a proposed change as `waiting on review: …`. After `checkout` and before the first close on that machine, they say `its pull request was opened from another checkout: /sdlc:close NNN goes on with it`. {docs S low}
- NIT: docs/REFERENCE.md:1670: "says so when that goes wrong" leaves out that `checkout` stops a `worktree_setup` after 15 minutes (`SETUP_TIMEOUT`). {docs S low}
- The builder asked reviewers to check the `AGENTS.md` shortening. I found nothing in it made false. It drops detail (the `Co-authored-by:` credit, `_read_fixups()`, `proposed_entry()`), and `docs/REFERENCE.md` or `closing.py` still carries it.
- The case in the CHANGE is also worth filing as a seed, since the refusal's wording misleads; `build/land-1.md` says the same. I read it from the code and ran nothing to reproduce it, and I saw no test for it in a grep of `tests/test_checkout.py`. A checkout of a proposed branch with one teammate commit on top would settle it.

**Done well:** the three-way resolution keeps 533's, 534's and 535's statements together in `AGENTS.md`. The line saying who writes the proposal record now names both close and `checkout`.

**Read:**
- The change's `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `build/land-1.md` and both earlier docs reviews.
- The diff from `f42d4078` for everything outside `.sdlc/work/` and `tests/`.
- The relevant parts of `docs/REFERENCE.md`, and greps of `README.md`, `docs/CONTRIBUTING.md` and `AGENTS.md`. I did not read these docs end to end.

**Commands run:** `git status`, `git diff`, `ls`, `cat`, `grep` and `sed -n`. I ran no tests and no gate.
