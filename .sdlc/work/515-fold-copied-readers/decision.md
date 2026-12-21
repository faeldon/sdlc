DECISION: READY

**Why:** All ten requirements (R1–R10) have code and a test or `checks.md` check, by the account of all five reviewers. Every verdict is PASS, and the build gate record is `GATE: PASS`. The four merges (`capped_park`, `shown_items`, `resolved_files`, `_terms`) keep their behaviour, and the two exemptions (the gate's all change folders, the landing's own folder only) are named at each call. Nothing suggests the spec was wrong, and I found no Critical or High finding.

**Open items** (all minor nits, none blocking):
- code reviewer: `factory.py:~6717` wraps the `unseen = …` expression in an awkward `# fmt: skip`. A local `entries` line would be cleaner.
- code reviewer: the `("factory.py", "landing")` pair could be dropped by renaming the factory's binding. The spec rejected that as out of scope.
- docs reviewer: the `CONTRIBUTING.md:213` substring example no longer cites a history. It is still true.
- security reviewer, Low: the gate's exemption now goes through `Path.resolve()`. A `.sdlc/work` replaced by a symlink could narrow the count, and a link pointing outside the root would crash the gate step, so it fails closed. Not realistically exploitable, and the landing has always resolved its folder this way.

**Decisions to confirm:** None. There is no `decisions.md`, so no blocking decision and no open default.

- SHOWN: the gate's `Untracked:` count now reads `git status --porcelain -z --untracked-files=all` instead of `ls-files --others --exclude-standard`. Same paths and the same count, but `git status` may refresh the index's stat cache under an optional lock.
- SHOWN: the diff edits `landing.py`, which is named in `[review] sensitive`, and the reader now lives there so later exemption edits get the deep review.

**For the person at ship:** Look first at `plugins/factory/scripts/landing.py` (`untracked_outside`, `decision_shown`, `conflicts_resolved`) and the gate's call in `factory.py` (~6716). Then look at `tests/test_modules.py`'s `KEPT_APART`, now five pairs. The change touches no published interface, and the factory's internal names are the only ones renamed.

- IMPACT: none — an internal refactor of the factory's readers. Nothing a holder of the previous release receives has changed.

There is no `notes.md`, so there are no `- [ ]` items and no `- UNDONE:` lines.
