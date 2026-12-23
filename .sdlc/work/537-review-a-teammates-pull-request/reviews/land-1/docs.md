VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:739: "The docs review is `sdlc:docs` at `/sdlc:ship` and the factory's `reviewer-docs`" leaves out `/sdlc:review-pr`, which now runs `sdlc:docs` too. The section on reviewing a teammate's pull request says so. {docs S low}

**The `AGENTS.md` conflict resolution holds:**
- **Count of writes:** the list under *Writes before a WAIT* has ten entries, and both places that give the count say ten.
- **Landing through a pull request:** it keeps the base branch's fixup-folding sentences. It also keeps this change's narrower rule, that close never approves or reviews and only `/sdlc:review-pr` posts a review.
- **Skills that write:** the list has both `review-pr` and `instruct`.
- **Updates paragraph:** it was only re-wrapped, apart from "nine" becoming "ten".

**Done well:** `docs/REFERENCE.md` matches `scripts/pull_review.py` on what is read, which reviewers run, when a post is refused and how a review is posted only once. No other line in the docs I searched still says the plugin never approves or reviews a pull request. The `docs/CONTRIBUTING.md` line that does say it is about `propose()`, where it's still true.

**What I read:**
- `intent.md`, `plan.md`, `build/land-1.md`, `decisions.md` and both of my earlier reviews.
- The diff of every changed `.md` file outside `.sdlc/work/`.
- `scripts/pull_review.py` and the start of `build/land-1.gate.md`, which records a passing gate.
- `AGENTS.md` as loaded in my context. For `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` I read the diff and searched them, not every line.
- I didn't get `spec.md`: the call that would have printed it exited 75 and the retry left it out. This verdict checks the docs against the diff and code, so it doesn't rest on the spec.

**Commands:** `git diff`, `git status`, `ls`, `cat` and `grep`. One call exited 75 for lack of machine slots, and I re-ran the parts the verdict rests on. I didn't run the tests or the gate.
