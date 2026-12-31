VERDICT: PASS

Last round's kept change is done. The `■ Pull requests no change owns` paragraph (docs/REFERENCE.md ~1867-1884) now matches `_unowned_step()`:
- A conflict, requested changes or failing checks is the person's only for a bot's pull request (`fix or close it on GitHub`). A fork's or anyone else's `waits on its author`.
- Otherwise a bot's and a fork's are the person's: `/sdlc:review-pr N`, then `merge it on GitHub`, or `update its branch on GitHub` when it is behind.
- A teammate's `waits on review`, `waits on its author to merge it` or `waits on its author`.

The ownership sentences also agree with the R1 direction. A branch only named like a change, such as `120-hotfix`, is listed.

## Notes
- NIT: docs/REFERENCE.md:~449-451: the reflowed paragraph still leaves a short line (`keeps them in`) before the long `sdlc-pull-requests.json` line. {docs S low}
- NIT: docs/REFERENCE.md:~1714: the `sdlc.py sync` sentence still sits on a long line after the new `pull_requests` sentence. {docs S low}
- NIT: docs/REFERENCE.md:~1873: the `Each line is ...` sentence runs to one very long line. {docs S low}

Done well: the step rules are stated by who wrote the pull request and what stops it. They match the code's order: stopped, then not approved, then auto-merge off, then behind.

I read AGENTS.md and the changed REFERENCE.md sections. I checked them against `_unowned_step()`, `_owned_branch()` and `_stopped()` in `scripts/sdlc.py`. I didn't run any commands, and I didn't read README.md or CONTRIBUTING.md in this round.
