VERDICT: CHANGES

- CHANGE: [context] AGENTS.md:83-84: it says a function lives in `closing.py`, `landing.py` or `train.py` "when it is close's, the push's, the lock's, the landing's or the train's, or only code there calls it". `closing.py` now also holds a release's pull-request ending, and `cmd_release()` calls its entries (`_release_pr`, `_ReleasePr`, `_forget_release`, added to `CLOSING_NAMES` in `tests/test_modules.py`). Edit it to "…close's, the push's, the lock's, a release's through a pull request, the landing's or the train's, or only code there calls it".
- CHANGE: [context] docs/REFERENCE.md:1896: it says, with no qualification, that in a repo with units "A tag the remote lacks may have only `Release …` commits after it, another unit's release". With `[git] land = "pr"`, `publish` now also pushes such a tag past landed work once the remote's base branch is where the local one is (`_tag_may_trail()`). Add after that sentence: "(with `[git] land = "pr"`, landed work may follow it too: *Through a pull request*, below)".

## Notes

- NIT: docs/CONTRIBUTING.md:381: the `scripts/closing.py` row says "close, the push and the main lock" and could add a release through a pull request {docs S low}
- NIT: scripts/closing.py:21: the docstring's placement rule names only "close's, the push's or the lock's named entries", though it now has release entries too {docs S low}
- NIT: docs/REFERENCE.md:67: the `remote` comment could say it is also where a `land = "pr"` release pushes `sdlc-release`, whatever `[git] push` says {docs S low}

**Done well:**
- *Releases*, *Through a pull request* in REFERENCE says what each run does, how to recover from a squash or a closed pull request, and what is left on disk.
- The *Only the named steps push* text matches the `_push()` and `_push_change()` call sites I grepped.
- The stale line "A release still pushes the base branch" is gone.
- The `RELEASE_LIFECYCLE` row and diagram were added beside the other lifecycle tables.

**Read:**
- **Docs:** `AGENTS.md`, plus the diffs and the matching passages of `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, found by search. I did not read those three end to end.
- **Change:** the diffs of `docs/PROCESS.md`, `docs/FEATURES.md`, the skills, `closing.py`, `sdlc.py` (added lines) and `tests/test_modules.py`; the start of the `run_records.py` diff; `intent.md`, `spec.md`, `plan.md` and `decisions.md`.
- **Commands:** only `git status`, `git diff`, `grep`, `sed`, `cat` and `ls`. I ran no gate or tests.
