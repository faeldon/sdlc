VERDICT: PASS

## Notes
- NIT: docs/CONTRIBUTING.md:688-689: the reflowed paragraph leaves one line far past the others, where the rewrap stopped. {docs S low}
- NIT: docs/REFERENCE.md:1948-1951: the same, one long line in the paragraph. {docs S low}
- Done well: the diff's observable changes are all documented. REFERENCE.md's pull-request step rule now covers the person's own fork's pull request: `waits on review`, where the login comes from (`gh`'s own config, no request to GitHub), and when it is unknown. CONTRIBUTING.md's *Writing a tracker* lists the optional `mine` key and says a tracker that leaves it out still works. The `_unowned_step()` and `_login()` docstrings agree with the code.
- I read AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md against the diff, and grepped them for other mentions of `review-pr N` and the listed keys. None went stale. I ran no commands.
