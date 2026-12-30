DECISION: READY

**Why:** All 17 requirements are built, and the reviewers' accounts cover each one. Code, docs and behaviour all return `VERDICT: PASS`. The round's gate record is `GATE: PASS`. The builder saw each new test fail on a deliberately broken build and pass again once it was put back. I found no open Critical or High finding and no disagreement. There is no `decisions.md`, so there are no open decisions or defaults. There is no `notes.md`, so there are no undone items.

I did not read `findings.md`. I judged from the three reviews and the build report.

**Open items**
- None. Three low nits were raised and none blocks the landing:
  - code reviewer: `moved_paths()` and `_undo_lines()` run `git diff-tree` twice on the same trees.
  - code reviewer: `finished_marked()` is read for rounds that are already `complete`.
  - docs reviewer: the README's `runs/moved.<session>.md` entry is one long sentence.

**Decisions to confirm**
- None.

**Person's step:** The builder's one `- PERSON:` step does not stand in for a test the repo could run. The tests already cover the stash, the staging from a copy, the stop and the nothing-trips-it cases offline. The step can only be seen in a live run, because it asks whether a reviewer's harmless command moves a path as a side effect (a build output, a lock file rewritten). That is the spec's own last Verification line.

**What the person should see at the landing**
- SHOWN: The builder's undo lines use `git update-index --add --cacheinfo …` and `git rm --cached -q -f -- …`, not the spec's exact wording. The extra `--add` and `-f` stop git refusing the line. — The spec names the shorter forms.
- SHOWN: The builder wrote no plan, and its failing tests are uncommitted. A builder may not commit, so the spec's "commit the failing tests first" step was not done. — It explains the spec's Verification ordering.
- SHOWN: Six roles now carry the shell watch: arbiter, code, behaviour, docs, security and test. A moved record stops a run until the person restores the paths and removes the record. — It is a new kind of stop in factory runs.

**A check only the person runs**
- PERSON: In the next real factory round with parallel reviewers, confirm that no `runs/moved.*.md` appears for read-only reviewers. If one does, read its `RAN:` lines and decide whether the host should ignore that path. The maintainer runs this.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py`: `cmd_agent()`'s two worktree readings, `edit_problems()`, the new `_decisions_locked()` lock, and `_judge_rounds()` with `finished_marked()`.
- No published interface changed beyond what the spec's *Contracts touched* names. `landing.py`, `autopilot.py` and `train.py` are untouched.

- IMPACT: patch — Factory runs gain a reviewer-move check, a lock on `decisions.md`, a finished-round mark and one fewer config read. Nothing a host configures or a release holder must do changes.
