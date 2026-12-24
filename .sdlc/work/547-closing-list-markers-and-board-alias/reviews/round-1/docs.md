VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1796: "The board links each change's issue by the same rule" doesn't say that the board reads each remote URL once, so an edit to `~/.ssh/config` shows only after the board restarts. `_issue_base()`'s docstring does say it. {docs S low}

**Done well**
- `docs/CONTRIBUTING.md` (*Writing a tracker*) documents `issues_url(url)` as optional. Its account of the None case, when it is called and what happens without it matches `_issue_base()` and `Tracker.issues_url()` in the diff.
- The one sentence added to `docs/REFERENCE.md` (*Trackers*) extends the existing SSH alias rule to the board's links without repeating it.

**Checked and still true**
- `docs/REFERENCE.md:400-405`, on close quoting the reference after a closing keyword. The wider pattern makes it hold for more shapes.
- `AGENTS.md` (*Trackers*, *The board*). The board loads the tracker only where `ids_mode()` is `github`, and it still writes nothing.
- `README.md` says nothing that this diff changes.

**Read**
- The change's `intent.md`, `plan.md` and `build/round-1.md`. It is Tier 1, so there is no `spec.md`.
- `git status --porcelain` and `git diff HEAD`, which ran on a later retry after earlier shell calls exited 75 for lack of a machine slot.
- `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` in full.
- `docs/REFERENCE.md` lines 1-2147 of 3203. I didn't read or search the rest, which begins in the retrospective section.
- The relevant parts of `scripts/board.py` and `scripts/trackers/github.py`.
