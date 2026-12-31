Still checking the change, nothing to report yet. I've read the diff, the intent, the tracker's `_gh()` helper, the callers of `open_proposals()` and the gate record, and I'm writing up the verdict now.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches**

1. **The pull request listing from GitHub** (`url`, `author.login`, `isCrossRepository`). This reaches `_login()`, where the URL's hostname becomes the `--host` argument of `gh config get user`.
2. **The environment** (`GH_TOKEN`, `GITHUB_TOKEN`, `GH_ENTERPRISE_TOKEN`, `GITHUB_ENTERPRISE_TOKEN`). These are only checked for being set. Their values are never read or logged.
3. **`gh`'s own config on this machine**, the stored login. It is only compared with each author's login, case ignored. It is never stored, logged or cached; only the true/false `mine` result is.

**STRIDE**

- **Tampering / injection:** none. The host goes to `subprocess.run` as one list item (`["gh", "config", "get", "user", "--host", host]`), with no shell. `urlsplit().hostname` parses it, and the URL is GitHub's own listing, so it isn't anyone's free text.
- **Spoofing:** a pull request could be tagged `mine` by mistake, for example when another account's token is in play. The Approach covers that case by leaving `mine` out when a token `gh` would use is set. Even when the tag is wrong, all it can do is drop a suggested `/sdlc:review-pr N` step. It allows or skips nothing that is checked: review-pr still refuses the person's own pull request itself, and no landing, merge or approval reads `mine`. The only reader is `_unowned_step()` at `sdlc.py:6202`, and `land_record.py`'s teammate listing ignores the new key.
- **Information disclosure:** the login is compared and thrown away. The cached listing in `pr_reading.py` holds a bool, never the login.
- **Denial of service:** `_login()` runs at most once per listing, within the listing's remaining time. A non-positive remaining time returns None, and a timeout or OSError means unknown, so the listing never fails. Both callers pass a number for the timeout (`pr_reading.py:152`, and `land_record.py:921` with 20.0), so `timeout - elapsed` can't be None.
- **Elevation of privilege:** none. No new tool, permission or write. No new network request either: `gh config get` reads local config.

**Medium / Low / Info**

- Info: the cached listing can carry a stale `mine` after `gh auth switch` until the cache refreshes. The only effect is one step's wording, and it fixes itself on the next listing. No fix needed.
- Info: GitHub owns the author logins and the host. A host string starting with `-` can't come from a real PR URL, and even then it is the value of `--host`, not a separate flag.

**What I checked:** the full diff of `scripts/sdlc.py`, `scripts/trackers/github.py`, `tests/fake_gh.py` and the docs, plus the list of new tests. I read `_gh()` (list argv, no shell, bytes I/O), `listed_of()`, and every reader of `mine` and of `open_proposals()`. The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, Scope: round, exit 0). I didn't run the gate.

- NIT: docs/CONTRIBUTING.md:689: the reflowed line `reads as anyone's). A tracker that leaves forks out, or gives none of these keys, still works: …` runs well past the file's wrap width; rewrap the paragraph {docs S low}
- NIT: docs/REFERENCE.md:1951: the line ending `…Anyone else's in the repo, the person's own included, is information alone:` runs past the wrap width; rewrap the paragraph {docs S low}
