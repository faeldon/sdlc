
**Resolved**

- **Quote the keywords, or drop the `#`?** Quote, with backticks around the reference alone. The number stays readable, and the pair is broken even where GitHub reads raw text.
- **Can `pr-check` read "delete branch on merge"?** Yes. GitHub's GraphQL has `deleteBranchOnMerge`, and it fits in the query the tracker already sends, so it is a real `met` or `unmet` line, not just advice text.
- **Nits:** all seven the intent names are taken in, and none is left out. The idea 2026-12-22-20 is covered by R15 and R16. It isn't on the nits line because it isn't a nit.

**For you to decide**

1. **When does setup mention PR mode?** I drafted one line in the final report for any repo tracked on GitHub, with no new question, file or key.
   - Your constraint says setup "changes nothing" for a repo that lands locally. If that covers the report too, limit the line to repos with `land = "pr"` already set.
   - The catch is that a team that hasn't heard of the setting then still won't learn of it from setup.
2. **Is it fine to update three `pr-check` test pins?** The new advice line changes the fake GitHub's settings answer and two tests in `tests/test_pull_request.py` that list the exact settings. I read "existing close, push and adoption tests pass unchanged" as not covering these. If it does, the new line can't be added.

**Worth knowing**

- I widened the quoting to the titles of review findings, since they go in the same body and could close an issue the same way.
- A "fixes #12" in the change's own commit message still closes issue 12 on merge, as it does in a local landing. The intent covers only the body.
- That GitHub ignores a quoted reference is an assumption I couldn't check offline. Verification has a short manual test for it.
- No design notes were named in the prompt, so I used none.
