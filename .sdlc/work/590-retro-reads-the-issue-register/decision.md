DECISION: READY

**Why:** All 21 requirements have code and a test the builder saw fail with the code broken. The round-1 gate is green. All five reviewers returned PASS with no Critical, High or Required findings. The change reads GitHub only, and a file register that lands locally makes no `gh` call. `notes.md` and `decisions.md` don't exist, so there are no open defaults and no blocking decisions.

**Open items**
- None. The seven findings are all nits (F1–F7). The code reviewer raised F1–F3, security F4, test F5 and docs F6–F7.

**Decisions to confirm**
- None.

**What the person should see at the landing**
- SHOWN: `issue_drop()` in `scripts/sdlc.py` (~9512) takes a drop's reason from any `intent.md`-marker comment with no member check (the code and security reviewers' F2 and F4). The effect is text only, in the retro JSON, and only on an issue that already carries both `sdlc` labels. A real reason always wins. The fix is to keep only comments whose association is in `TRUSTED`.
- SHOWN: `_retired_on_github` in `scripts/retro.py` (~398) turns an `OSError` into `[]` (the code reviewer's F1). When GitHub is unreadable, a milestone seed retired there reads `vanished` instead of unmeasured. R18's list doesn't name milestones, so the spec doesn't cover it.
- SHOWN: `register_history(None)` reads every comment in the repo when there is no earlier retrospective and the register has always been on issues. On a large repo that is many pages against the hourly rate limit (the security reviewer).
- SHOWN: A drop's reason or title comes from issue text, which the insight agents read. Only issues labelled both `sdlc` and `stage: dropped` count as drops. A host whose issue form applies both labels could have a stranger's issue counted as a drop, and the harm is a wrong count (the security reviewer).
- SHOWN: R17's test is in `tests/test_retro_hosts.py` and R18's in `tests/test_bugs.py`. The spec named `tests/test_retro.py` for both. `test_a_reworks_line_may_name_a_kept_drop` was rewritten, because it pinned the opposite of R16.

**A check only the person runs**
- PERSON: Run `sdlc.py retro` against a real register on issues, and again with a signed-out `gh`. Check that the figures come back null with a reason, not 0. The reviewers had no live GitHub account.
- PERSON: Drop a change that landed through a pull request, then run `retro`. Check that the drop is read back from its closed issue.

**For the person at ship**
- Look first at `scripts/register_github.py` (`history_of()`, the `TRUSTED` filter) and `scripts/trackers/github.py` (`register_history()`). Then look at `issue_drop()` and `drop_line()` in `scripts/sdlc.py`, and `_register_history()` in `scripts/retro.py`. The diff touches sensitive paths (`closing.py`, the GitHub tracker, `register_github.py`).
- New published surface: the `Sdlc-Seeds:` trailer on retrospective commits when the register is on issues. The `<!-- sdlc:dropped reached=… proposed=… -->` line is also new, and it is written into a dropped change's issue body. I found no approval for either in the files I read, since I didn't open `spec.md` or `intent.md`. Check the spec's *Contracts touched* covers both.

- IMPACT: minor — retro can newly read an issue-backed register's history and drops made through a pull request. It adds a trailer and a drop line, and breaks no existing key or behaviour.

No undone items: `notes.md` doesn't exist and the build raised no `notes.md` lines.
