
**Resolved**

- **Where does the deletion happen?** In the local release that follows the closed pull request. `_release_pr()` already runs there and reads the record and GitHub's answer before `cmd_release()` forgets the record.
- **Does it follow `git.push`?** Yes. The intent's Contracts line says so, and a local release with `git.push` off asks "Nothing is pushed". The branch is then left, and the report gives the command.
- **Should the record outlive the local release?** No. When the branch is left, only the existing ref `refs/sdlc/proposed/sdlc-release` stays. The next proposal from this clone then knows the commit is release's own and replaces it, and its question says so. Another clone still gets today's refusal.
- **Does `RELEASE_LIFECYCLE` gain a move?** No, `closed → None` by `release` is already declared.
- **Which test file?** The intent names `tests/test_release_pr.py`, which doesn't exist. The tests go in `tests/test_release_pull_request.py`.

**Nits**

- **Taken: 2026-12-23-6** (cost S, `scripts/closing.py`, which this design edits), as R15 and R16. Its fix also touches `_restore_release()` in `scripts/sdlc.py`. As the nit words it, the fix could delete an ignored file of yours that `after_bump` force-staged, so R16 keeps those.
- **Left:** none.

**For you to settle**

- **A policy sentence changes.** AGENTS.md says the forced push happens "only where the repo lands through a pull request". This deletion happens after the key is back at `local`, so approving the spec approves rewording that. If you'd rather keep the sentence, the branch would only be reported here, and the next proposal would replace the leftover commit.
- **A release proposed but never given a pull request** (a first run that stopped after its push) also leaves the branch. I report it and don't delete it, because release can't tell "no pull request" from "GitHub couldn't be read", and deleting the branch would close an open one. The next proposal still doesn't stop on it. Deleting there too would tidy more, at that risk.
