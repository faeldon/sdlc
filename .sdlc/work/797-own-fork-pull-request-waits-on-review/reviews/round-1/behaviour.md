VERDICT: PASS

- FINDING: The change is uncommitted in the worktree (modified files plus an untracked `.sdlc/work/`). I reviewed the working tree, not a commit.

## Notes
- There is no `checks.md` and no `spec.md`. This is Tier 1, so I used the intent's Approach as the spec.
- I ran no acceptance checks.
- I did not exercise the path against a live `gh` login or a real fork pull request.

## Evidence
- **Gate:** `build/round-1.gate.md` records `GATE: PASS` (`./check.sh --round --remote`, exit 0, scope round). I did not rerun it.
- **Tracker:** `open_proposals()` follows the Approach.
  - It adds `mine` only for a fork pull request that is not a bot's and has an author.
  - It calls `_login()` once per listing, with the time left from the listing's own timeout. It reads only the first such pull request's URL, so the host comes from that link.
  - `_login()` returns None, so `mine` is left out, when any of these holds:
    - the host is missing;
    - no time is left;
    - a token `gh` would use for that host is set (`GH_TOKEN` or `GITHUB_TOKEN` for github.com, localhost and `*.ghe.com`; the enterprise tokens for other hosts);
    - the read times out, raises `OSError`, exits non-zero or prints nothing.
  - The compare is case-insensitive (`.lower()` on both sides).
  - `gh config get user --host <host>` reads local config, so GitHub gets no new request.
- **Step rule:** in `_unowned_step()`, an unapproved pull request whose `by == "fork"` and `mine is True` now returns `waits on review`, with no command and not yours.
  - A fork pull request with `mine` false or missing still gets `/sdlc:review-pr N`.
  - The stopped and approved branches are unchanged, as the Constraints require.
  - `unowned_proposals()` passes the whole entry dict into `_unowned_step()`, so `mine` reaches it.
  - `pr_reading.py` doesn't touch `mine`, so a cached listing without it reads as unknown, as the Approach says.
  - `yours` is False for the person's own pull request, so it is not counted as theirs.
- **Tests:** `tests/test_pr_reading.py` ran with 180 passed (about 63s). Per the diff stat, `tests/fake_gh.py` and the docs (`REFERENCE.md`, `CONTRIBUTING.md`) were also changed.
