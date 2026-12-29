DECISION: READY

**Why:** The change meets its Outcome. `_docs_applies()` now asks git only for tracked files. It takes untracked docs from the diff reading that `_passes_report()` already holds. Checks (a), (e) and (c), the ones that need no file list, now run before (b), so a diff outside `tests/` asks git nothing. Both reviewers returned PASS. The round gate and the full check passed. Two new tests pin the git calls and the untracked-doc case. The builder's break-the-code runs show both fail without the change.

**Open items:** None. The code reviewer's one nit (F1, `scripts/sdlc.py:14884`) is closed as minor. It is below the filing bar.

**Decisions to confirm:** None. This change has no `decisions.md` and no open defaults.

- SHOWN: Non-ASCII untracked file names now come from `changed_paths()`, which reads with `core.quotePath=false`. The old listing quoted them and never matched them as files. In `preflight` and `ship` such a doc is already settled earlier, so the answer doesn't change.
- SHOWN: `factory.py:1645` keeps its own `ls-files --cached --others --exclude-standard`. The intent says `docs_review()` behaves as before, and `tests/test_factory_docs.py` still passes.
- SHOWN: The `check` run warned that the remote gate mirror's Actions budget runs out around 2026-12-31. The builder's note says raising it by $1 would carry it through.

**For the person at ship:** Look first at `_docs_applies()` and the one `diffed=changed` argument in `_passes_report()`, both in `scripts/sdlc.py`. Check that the order of (a), (e), (c) and (b) cannot change the answer. The change touches no published interface. `changed_paths()` keeps its return shape, and `pull_review.py` still passes its own `files`.

- IMPACT: none — Nothing anyone receives changes. One git process fewer runs, and the report's keys and wording are the same.

There is no `notes.md` and so no unticked `- [ ]` items. I give no `UNDONE` lines.
