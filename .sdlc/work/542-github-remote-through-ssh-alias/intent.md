---
id: 542
slug: github-remote-through-ssh-alias
tier: 1
impact: patch
stage: shipped
created: 2026-12-23
opened: 2026-12-23T12:02Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-23-7
depends_on: []
serves: [O1]
origin: self
---

# 542 — A GitHub remote reached through an SSH host alias is known as GitHub's

## Problem

The GitHub tracker, `scripts/trackers/github.py`, knows a remote as GitHub's only by the literal
text `github.com` in its URL. `_remote_of()` matches `github\.com(?::\d+)?[:/]+<owner/name>`
against `git remote -v`, and `unavailable()` looks for `github.com` in the same output. A remote
whose URL uses an SSH host alias from `~/.ssh/config`, such as `git@github-work:o/r.git` (the usual
way to use a second GitHub account on one machine), has neither. Two things fail on such a remote:

- `review-pr` refuses with "no remote of this checkout points at o/r".
- `unavailable()` reports "no remote on github.com", so the whole tracker is unavailable there,
  even though `gh` itself works. That covers issues, sync, pull requests, CI and triage.

`gh` resolves such an alias itself, by asking `ssh -G <alias>` for its `hostname`.

Left undone by 537-review-a-teammates-pull-request, carried forward when it landed. It was read
from `_remote_of()`'s pattern, never tried on a real alias.

## Outcome

- A remote whose host is an SSH alias whose `ssh -G` `hostname` is `github.com` counts as GitHub's
  for both `_remote_of()` and `unavailable()`. So `review-pr` finds it, and the tracker is available
  there.
- A remote on any other host, or an alias resolving to another host, is still not GitHub's.
- With no `ssh` on the path, or an `ssh -G` that fails, a remote is read exactly as today. Nothing
  is refused that wasn't before.
- Resolving opens no connection: `ssh -G` reads the configuration and prints it. It runs at most
  once per host per call, with a timeout.
- Tests in `tests/test_pull_review.py` (or the GitHub tracker's tests) use a fake `ssh` on the path
  to check:
  - an alias resolving to `github.com` is matched by both readers;
  - one resolving elsewhere is not;
  - an `ssh -G` that fails leaves today's answer.
  The first fails on today's code.
- **Moves O1:** a GitHub repo cloned through an account alias works with the plugin unchanged.

## Adds or removes

It adds one fallback to how a remote's host is read: for an `scp`-style or `ssh://` URL whose host
isn't `github.com`, ask `ssh -G` what the host is. It adds no key, and no setting for the person to
fill in. Nothing underneath would do instead. Git keeps the alias as written in the URL, and only
ssh's configuration knows what it stands for.

## Affected

- **Area:** the GitHub tracker's reading of the checkout's remotes, which every tracker call and
  `review-pr` rely on.
- **Files & components:** `scripts/trackers/github.py` (`_remote_of()`, `unavailable()`, a small
  shared host reader), and its tests.
- **Downstream:** every host repo with `archive.target = "github"` whose remote uses an SSH alias.
  Those with a plain `github.com` remote see no change.
- **Contracts:** AGENTS.md's *Trackers*: a tracker never reads `.sdlc/`, and core never calls
  `gh`. *The scripts run on Windows*: the `ssh` call names `encoding="utf-8"`, is never
  `shell=True`, and is skipped when `ssh` isn't on the path.

## Constraints

- No network: `ssh -G` only, never a connection, `ssh -T` or `gh` call to test the alias.
- Today's answer stands wherever the alias can't be resolved.
- The tracker still never reads `.sdlc/`.

## Open questions

- Should an `insteadOf` rewrite (`url.<base>.insteadOf`) be read too, through `git ls-remote
  --get-url`? The Approach leaves it out, since `git remote -v` already shows the rewritten URL.

## Approach

In `scripts/trackers/github.py`, add a helper that gives a remote URL's host. For an `scp`-style
`user@host:path` or an `ssh://` URL, it runs `ssh -G <host>` (no shell, `encoding="utf-8"`, a short
timeout, skipped when `shutil.which("ssh")` finds none) and reads its `hostname` line, keeping the
host as written when that fails. Cache its answer per host for the call. Use it in `_remote_of()`,
matching `owner/name` on a remote whose host reads as `github.com`, and in `unavailable()` in place
of the literal `github.com` search. Add the tests from the Outcome with a fake `ssh` script on
`PATH` that prints `hostname github.com` for one alias, and fails for another.
