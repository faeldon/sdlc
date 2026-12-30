VERDICT: CHANGES
- CHANGE: [context] docs/REFERENCE.md:~357: The new paragraph lists `pull`'s `state` values as `current`, `ahead`, `pulled`, `diverged`, `left`, `unreadable` or `absent`. It then says "`behind` there is what the run would pull". `skills/close/SKILL.md` and `skills/release/SKILL.md` both branch on `pull.state` being `behind`, and `closing.py` (~1626) handles that state. `behind` is a value the reader needs, so add `behind` (only under `--check`) to the list.

## Notes
- NIT: skills/close/SKILL.md:~114: the new `pull` paragraph is added mid-line, right before "**If there are refusals, stop here**". It sits on the same line as the preceding text, so it reads as run-on. {docs S low}
- NIT: skills/release/SKILL.md:~97: the new `pull` sentence hard-codes `main` where the surrounding text also says `main`, but the Step 2 text uses `<git.base>`. {docs S low}
- Done well: AGENTS.md says the pull is not a new exception to the confirm-before-writing rule, and it names `closing.landing_pull()`. The REFERENCE paragraph states each refusal and what nothing-landed means. The "Closing" map line points at the pull instead of repeating it.
- I read AGENTS.md, README.md, docs/CONTRIBUTING.md (grep only; it has no pull or landing text that the diff touches), docs/REFERENCE.md and the 685 intent. I also read the diffs of AGENTS.md, REFERENCE.md, the close and release skills and `sdlc.py`.
- I didn't read the spec or plan, and I didn't read the whole of `closing.py`. I only grepped it for the `behind` state.
