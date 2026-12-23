VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1772: the inserted sentences leave the line "labelled `sdlc`, `tier: N`, `stage: <stage>`" wrapped much shorter than its neighbours; reflow the paragraph {docs S low}

**Done well:** the new sentence in `docs/REFERENCE.md` (the `github` tracker bullet) matches the code. A host that isn't `github.com` counts when `ssh -G` reports its `hostname` as `github.com`, and that opens no connection. It also states the tracker's requirement, `gh` and a github.com remote, in the place a host would look.

**Still true after the diff:**
- `docs/REFERENCE.md:478`: `review-pr` needs a remote that is the pull request's repo.
- `docs/CONTRIBUTING.md:414`: `unavailable()` doesn't touch the network.
- `docs/CONTRIBUTING.md:456`: `pull()` returns `{why}` when no remote here is the pull request's repo.
- `README.md:44`: GitHub issues need the `gh` CLI, logged in.

I found no doc that needs another line, and the prompt named no stale lines.

**What I read:**
- The intent and `decisions.md`. This is a Tier 1 change, so there is no `spec.md` or `plan.md`.
- `git status` and `git diff`, plus `pull()` in `scripts/trackers/github.py`.
- `AGENTS.md`, from my session context.
- `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` by searching for the affected terms and reading the matching passages, not end to end.

My first search exited 75 because the machine's slots stayed short, and it ran on the retry.
