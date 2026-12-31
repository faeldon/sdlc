# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e79e60e5-bd7f-4b2b-a328-7d9baf6528b9
Task: review

### Call 1

Command:
    ls .sdlc/work/797-own-fork-pull-request-waits-on-review/ .sdlc/work/797-own-fork-pull-request-waits-on-review/build; cat .sdlc/work/797-own-fork-pull-request-waits-on-review/intent.md; cat .sdlc/work/797-own-fork-pull-request-waits-on-review/spec.md 2>/dev/null; cat .sdlc/work/797-own-fork-pull-request-waits-on-review/checks.md; git diff --stat 36059f8649d8e4c4e699e0d7a31e15b6f4fdd8c2 HEAD
Exit: 0
Output:
    ## Approach

    - **The tracker.** `open_proposals()` gives each fork's pull request that isn't a bot's a `mine`: true,
      false, or left out when unknown. It reads the login with `gh config get user --host <host>`, the host
      taken from the pull request's own link, since `gh config get user` with no host finds nothing. It runs
      at most once a listing, inside the time the listing has left, and only when a person's fork is listed.
      Logins are compared without case.
    - **When it is unknown.** A token in the environment that `gh` would use for that host (`GH_TOKEN` or
      `GITHUB_TOKEN`, and `GH_ENTERPRISE_TOKEN` or `GITHUB_ENTERPRISE_TOKEN` for a server of the host's own)
      may be another account's, so no login is read. A failed, slow or empty read is unknown too, and never
      fails the listing.
    - **The step.** `_unowned_step()` takes `mine` from the entry, and before approval gives `waits on
      review`, with no command and not the person's. A listing cached before this change has no `mine`, and
      reads as unknown.
    - **Tests and docs.** Tests cover the person's own, someone else's, each unknown case, a login differing
      only in case, and that `gh` is asked nothing new of GitHub. `docs/REFERENCE.md` and the tracker's
      interface in `docs/CONTRIBUTING.md` say it.
    (eval):1: no matches found: .sdlc/work/797-own-fork-pull-request-waits-on-review/spec.md
    (eval):1: no matches found: .sdlc/work/797-own-fork-pull-request-waits-on-review/checks.md

### Call 2

Command:
    cat .sdlc/work/797-own-fork-pull-request-waits-on-review/build/round-1.gate.md | head -30; git diff 36059f8649d8e4c4e699e0d7a31e15b6f4fdd8c2 HEAD -- scripts | head -300; git status --short | head
Exit: 0
Stages: 0 0
Output:
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c311e8821fb64b15fcd6fb5258c38da015b26f05
    Changed: f66468bd75cf6b36d772f42b76a9bb6b360468ae3185f6638b004197fb0d19fe
    Build: cf732fd4c4319446
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 368.8s, ended 2026-12-31T12:32:23Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M tests/fake_gh.py
     M tests/test_pr_reading.py
    ?? .sdlc/work/

### Call 3

Command:
    git diff -- scripts
Exit: 0
Output:
    +    def _login(self, url: object, timeout: float) -> str | None:
    +        """The login `gh` keeps on this machine for the host of the pull request at `url`, or None
    +        when it can't be told for certain (797): a token in the environment `gh` would use for that
    +        host, which may be another account's, no login kept, or a read that fails or runs past
    +        `timeout` seconds. Reads `gh`'s own config, never the network."""
    +        host = urlsplit(url).hostname if isinstance(url, str) else None
    +        if not host or timeout <= 0:
    +            return None
    +        hosted = host in ("github.com", "localhost") or host.endswith(".ghe.com")
    +        if any(os.environ.get(name) for name in (HOST_TOKENS if hosted else SERVER_TOKENS)):
    +            return None
    +        try:
    +            out = self._gh("config", "get", "user", "--host", host, timeout=timeout)
    +        except (subprocess.TimeoutExpired, OSError):
    +            return None
    +        login = out.stdout.strip() if out.returncode == 0 else ""
    +        return login or None

         def _allows(self) -> dict:
             # `gh` fills `{owner}` and `{repo}` in from the checkout's own remote.

### Call 4

Command:
    grep -n "mine" scripts/sdlc.py scripts/board.py scripts/trackers/github.py | head -30; grep -n "def unowned_proposals" -A40 scripts/sdlc.py | head -70; uv run --group dev pytest tests/test_pr_reading.py -q 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    3943-            "number": number, "title": _plain_words(p.get("title"), UNOWNED_TITLE),
    3944-            "author": _plain_words(p.get("author") or "?", UNOWNED_AUTHOR), "by": by,
    3945-            "said": proposal_facts({**p, "auto_merge": None}), "step": step, "command": command,
    3946-            "yours": yours, "url": p.get("url"),
    3947-        })  # fmt: skip
    3948-    listed.sort(key=lambda one: (not one["yours"], one["number"]))
    3949-    return {"listed": listed, "quiet": quiet}
    3950-
    3951-
    3952-def _owned_branch(entry: dict, owned: set[str]) -> bool:
    3953-    """Whether a listed pull request is a change's or the plugin's own: the repo's, on a branch in
    3954-    `owned`, `RELEASE_BRANCH` or a record's. A fork's never is, whatever its branch is called."""
    3955-    if entry.get("fork"):
    3956-        return False
    3957-    branch = str(entry.get("branch") or "")
    3958-    return bool(branch in owned or branch == RELEASE_BRANCH or RECORD_BRANCH_RE.fullmatch(branch))
    ........................................................................ [ 40%]
    ........................................................................ [ 80%]
    ....................................                                     [100%]
    180 passed in 62.89s (0:01:02)

### Call 5

Command:
    grep -n "mine\|fork" scripts/pr_reading.py | head -20; grep -rn "listed_of" scripts | head
Exit: 0
Stages: 0 0
Output:
    9:open into the base, a fork's among them; which of them are a teammate's change, and what is said
    scripts/trackers/github.py:284:def listed_of(pr: dict) -> dict:
    scripts/trackers/github.py:499:        shape with `listed_of()`'s keys, `more` whether the limit cut the listing. One that can't
    scripts/trackers/github.py:510:        listed = [listed_of(p) for p in rows[:limit]]

