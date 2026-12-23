DECISION: READY

**Why**
Every point of the intent's Outcome is built and has a test, and all five reviewers passed round 2. The one change kept from round 1, a test that fails without the `ssh -G` timeout, was made, and the behaviour reviewer saw it fail with the timeout removed. I ran nothing myself; the round gate record is `GATE: PASS` at round scope.

**Open items**
None. No CHANGE is unresolved.

**Decisions to confirm**
- SETTLED: D1: the intent's Outcome counts an alias only when its `ssh -G` `hostname` is `github.com`, and says an alias resolving to another host is still not GitHub's. The code matches that (`_alias_path()` in `scripts/trackers/github.py`). A remote written as `git@github.com:…` is still matched by its text before ssh is asked, so GitHub's port-443 setup under `Host github.com` does not regress.

**What the person should see at the landing**
- SHOWN: `unavailable()` and `_remote_of()` try the literal `github.com` text first and ask `ssh` only when that finds nothing, where the Approach words it as a replacement — it keeps the Outcome's "nothing is refused that wasn't before", and `notes.md` explains it for `unavailable()`
- SHOWN: the alias was only ever tried against a fake `ssh` — no reviewer or builder used a real `~/.ssh/config`

**A check only the person runs**
- PERSON: in a clone whose remote uses a real SSH alias of github.com, run `/sdlc:status` or `/sdlc:review-pr` and see that the remote is found; anyone with such an alias can run it

**For the person at ship**
- Look first at `SSH_URL_RE`, `_alias_path()` and `_ssh_host()` in `scripts/trackers/github.py`, a sensitive path. The host taken from the remote's URL can't start with a dash, no shell is used, and the answer must equal `github.com` exactly.
- The round 2 rework touched only `tests/test_pull_review.py`.
- No new published interface, config key or setting.

- IMPACT: patch — a GitHub remote reached through an SSH alias now works as a plain `github.com` remote already did, and nobody has to do anything differently

**Undone items**
- UNDONE: The board builds its issue links from the remote's URL by its own pattern (`GITHUB_RE` in `scripts/board.py`, `_issue_base()`), so a repo reached through an SSH alias shows no issue links. Read from the code, not tried. → nit: scripts/board.py: The board shows no issue links for a remote reached through an SSH alias {robustness S low}
