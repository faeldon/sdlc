VERDICT: PASS

No Critical or Required findings. I read the diff against R1–R12 and the gate record. I ran no tests, because the gate record (`build/round-1.gate.md`) is `GATE: PASS` and nothing I read called for a named run.

## Notes

- Correctness:
  - R1: `_config_at` shows first and probes the ref only when the show fails. All four answers are kept, and a config that won't parse costs one process.
  - R2: `main()` reads `repo_root()` once, and `own_script` still runs before parsing.
  - R3/R4: `preflight` reads the diff once and hands `found` to each part. A missing merge base is `None`, which is told apart from `_UNREAD`, so each part stays null and `problems` still names it.
  - R5: ship reads status twice, and the second read comes after the stamp.
  - R6: `ignore_reading` makes one `check-ignore` call. Whole-folder detection looks only at non-negated rows for the folder path. It also keeps the old wording and order, so `config` can still warn about both.
  - R7: `analyzed_ignores` shares the reading only when `root` and `home` resolve to the same checkout.
  - R8: `_checkouts()` is now the single parser, `worktrees()` filters it, and `next_id` lists once under the lock.
  - R9/R10: the board's deadline is a per-`state()` `functools.cache` that runs on first need, and the `statuses` dicts live only for one run.
- Contract: no module cache was added. `_UNREAD` is a marker, not a cache, and `closing.py` is untouched.
- Tests: every count test went red before its code changed, and the report gives the mutation that fails each one.
- Comments: the comments added are pointers to requirements (`671 R#`) or constraints the code can't show, so none needs removing.
- NIT: scripts/sdlc.py:1263: the `listed=_UNREAD` parameters are untyped across about 20 signatures. A one-line alias for `_checkouts()`'s return type would make the signatures readable. {style S low}
- NIT: `.sdlc/work/671-sdlc-commands-read-git-once/notes.md`: its three unticked items need a disposition before ship will stamp, as the builder says. {docs S low}
- Done well: `_checkouts` is now one parser, and `_UNREAD` is kept apart from `None` so that "no merge base" is never confused with "not given".
