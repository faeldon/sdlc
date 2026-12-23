VERDICT: CHANGES

- CHANGE: [context] docs/CONTRIBUTING.md:448: it says `/sdlc:review-pr` "needs three more, and refuses a tracker without them", but `scripts/pull_review.py` also calls the tracker's `upstream_unavailable()` (in `_runs_here`) and `login()` (in `review_read` and `_moved`). Neither is named in CONTRIBUTING.md, and `REVIEW_NEEDS` doesn't check them, so a tracker written from this section would crash instead of being refused. Edit: after the three bullets, add "It also calls `upstream_unavailable()` (why the tracker can't be used here, such as `gh` missing or not logged in, else None) and `login()` (the login a review posts as, or nothing when it can't be read); a tracker that has the three needs these too."

## Notes

- NIT: docs/REFERENCE.md:702: "The docs review is `sdlc:docs` at `/sdlc:ship` and the factory's `reviewer-docs`" leaves out `/sdlc:review-pr`, which now runs `sdlc:docs` too. The new section says so. {docs S low}

**Done well:** REFERENCE.md and AGENTS.md now limit "never approves or reviews" to close and say who does post a review. The counts went to ten in both places in AGENTS.md. The new reference section matches `pull_review.py` on what is read, who reviews, the four answers and posting once.

**What I read:**
- The change's `intent.md`, `spec.md` and `plan.md`.
- The diff of `README.md`, `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `docs/PROCESS.md`, `docs/REFERENCE.md`, `skills/close/SKILL.md`, the three agent files, `scripts/sdlc.py`, `scripts/trackers/github.py` and `scripts/retro.py`.
- The new `scripts/pull_review.py` and `skills/review-pr/SKILL.md`.
- Of the named docs, `AGENTS.md` as loaded in my context. For the other three I read the diff, searched with `grep` and read a few passages, not every line.

**Commands:** `git status`, `git diff`, `grep`, `cat` and `sed`. Some calls exited 75 for lack of machine slots. I re-ran what the verdict rests on. I didn't open `decisions.md`, since the call that included it never ran; I raise no decision here.
