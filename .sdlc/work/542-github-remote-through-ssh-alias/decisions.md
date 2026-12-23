# Decisions

- [x] D1 (builder round 1, default): Should an alias whose `hostname` is `ssh.github.com` (GitHub's SSH over port 443) count too? Going ahead with `github.com` only unless told otherwise. → settled by the approver: the intent's Outcome counts an alias only when its `ssh -G` `hostname` is `github.com`, and says an alias resolving to another host is still not GitHub's. The code matches that (`_alias_path()` in `scripts/trackers/github.py`). A remote written as `git@github.com:…` is still matched by its text before ssh is asked, so GitHub's port-443 setup under `Host github.com` does not regress.
  - OPTION: `github.com` only — exactly what the Outcome says; an alias set up for port 443 stays unknown, as today
  - OPTION: count `ssh.github.com` too — covers people behind a firewall that blocks port 22; goes past the Outcome's wording, and needs one more test
  - WHY: the Outcome names `github.com` and says an alias resolving to another host is not GitHub's
  - REASON: spec
