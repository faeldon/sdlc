VERDICT: PASS

## Notes

I found nothing Critical or High. The change has one trust boundary that matters: a bug's details now come from GitHub issue comments, and close copies them into its `Close` commit's `Sdlc-Fixes:` line. The retrospective reads them back from there.

**Trust boundaries, by STRIDE**
- **Spoofing and tampering: a stranger's comment.** `entries_of()` reads every holder through `history_of()`, which skips any comment whose `association` is not in `TRUSTED` (`OWNER`, `MEMBER`, `COLLABORATOR`), at `register_github.py:1638`. That holds on both paths: the cached open holders and the listing of issues of any state. A non-member can't plant a severity, an origin or paths in a `Close` commit, so the intent's constraint holds. `test_a_fixed_bug_is_read_by_id_open_or_retired` covers a stranger's mark being left out.
- **Tampering: injecting a trailer.** A member's field value can't start a new trailer line. `parse_entries()` splits on `splitlines()` (`sdlc.py:2704`), so a value holds no `\n`, `\r` or other line break. The only freedom left is free text inside the member's own `Sdlc-Fixes:` line, such as spaces in `Introduced by`, which the file register always allowed. A member is already trusted to write the register.
- **Information disclosure.** Nothing new reaches a log, report or commit beyond the entry's own fields. `history_of()` keeps no login. In close's report, `fixes_unknown.why` carries `gh`'s stderr, the same text `fresh()` already writes into the cache and status.
- **Denial of service.** A failed read never stops a close. `entries_of()` raises only `OSError`, which `fix_trailers()` catches and turns into `unknown` plus a reason. The listing is capped at 500 per label by `holders()`.
- **Elevation, and the read-only promise.** The retrospective's `fixed_bugs()` asks GitHub only when the base branch's `register_backend` is `issues`. It writes nothing: `entries_of()` reads the cache but never saves to it. `test_a_file_register_s_unknown_fix_asks_github_nothing` confirms a file register makes no `gh` call. All `gh` calls stay in the tracker; core only gets dicts back.

**Other checks**
- There are no new dependencies, no shell or path built from untrusted text, and no destructive step.
- No history is rewritten. Values only fill an `unknown` on records held in memory and never replace a recorded value.

**Lower-severity notes**
- `fixed_bugs()` is called three times in one report (window changes, every change, and `bugs_retro`'s history). `_once` is keyed by the set of ids, so different sets can each cost a full listing. That is a cost question, not an exposure.
- `entries_of()` trusts the cache's shape (`h["comments"]`). A hand-edited or damaged `REGISTER_CACHE` could raise `KeyError`, which `fix_trailers()`'s `(OSError, ValueError)` doesn't catch, and that would break close's promise never to fail on this. The cache is the plugin's own state in the git common dir, so this isn't exploitable.

- NIT: scripts/register_github.py:1708: catch a holder with no `comments` in the cached reading (`h.get("comments") or []`), so a damaged cache can't raise past `fix_trailers()` and stop a close {robustness S med}
- NIT: scripts/retro.py:4822: the retrospective can list every holder up to three times, once per call to `fixed_bugs()` with a different set of ids; one read per command, keyed by the repo alone, would do {robustness S low}

**What's done well:** a failed GitHub read is recorded as `unknown` with a reason, never as zero. A file register's lines and figures are unchanged. The cache shortcut is used only when it is fresh and holds every id it was asked for.

**What I ran:** the change's 11 new tests in `tests/test_bugs.py` and `tests/test_register_github.py`, all passing. The gate record `build/round-1.gate.md` shows PASS, scope round, exit 0.
