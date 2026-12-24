VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:391: it says `status` and the board read "each pull request at most once every five minutes", but that limit applies to each of them separately. `status` can't see the board's in-memory reading, so with both in use a pull request or the list can be asked for twice in five minutes (spec, *The board*; `scripts/pr_reading.py`'s docstring). Change the start of the paragraph to: "They read it through the tracker: `status` and a running board each ask for a pull request at most once every five minutes (so at most twice with both in use), and again at once after close pushes, and as often for one list of the pull requests open into the base branch, …". This keeps the phrase `checks.md` looks for, "at most once every five minutes".

## Notes

- NIT: AGENTS.md:200: "read through the tracker at most once in `PR_EVERY`" has the same per-reader limit; "by each" would make it exact {docs S low}
- NIT: docs/FEATURES.md:59: "read at most once every five minutes" could also say "by each" {docs S low}
- NIT: scripts/board.py:1436: the comment still says the proposal's words are "what close last saw", but they now include GitHub's reading {docs S low}

**Done well**
- Every place that said `status` and the board never ask GitHub, or that only close learns of a merge, was rewritten. That covers REFERENCE, AGENTS.md and `skills/close/SKILL.md`.
- The write count in AGENTS.md went from three to four, and it now names the new cache.
- CONTRIBUTING documents the new method, keys and module.
- `skills/status/SKILL.md` says which lines are waits and which are the person's step.

**What I read**
- The change folder's `intent.md`, `spec.md`, `plan.md` (the first two partly cut off in the combined output; `spec.md` then read whole), `decisions.md`, `checks.md` and `build/round-1.md`.
- The diff of `scripts/`, `docs/`, `skills/` and `AGENTS.md`, and the new `scripts/pr_reading.py`. I didn't read the test diffs.
- The relevant parts of `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `README.md` and `skills/dashboard/SKILL.md`.

**Commands**
- `git status`, `git diff`, `git log`, `sed` and `grep` across the docs for claims the change could have made false.
- Two of the grep commands first exited 75 because the machine had no free slot. Both ran when tried again.
- I ran no tests or gate.
