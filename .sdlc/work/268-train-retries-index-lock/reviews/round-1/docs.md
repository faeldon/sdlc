VERDICT: PASS

No doc is false after this diff, and nothing it adds needs a second home. The factory README is the one doc the diff touches. Its new sentence on the lock retry matches the code: `LOCK_TRIES` is 4 and `LOCK_WAIT` is 2 seconds. The "never ejects" claim matches the `_land_refused` change, and the loop's lock stop gives rerunning the landing as the way on.

## Notes
- NIT: plugins/factory/README.md:~109: the edited bullet leaves a very long line (`...rerun /sdlc-factory:land to go on past it. train --cancel stops the loop after the step`). Rewrap it. {docs S low}
- Done well: the README sentence says what the reader needs (a lock is retried, then the stop names it and never ejects) and no more. It also adds no restatement to AGENTS.md, which is the right call.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (checked for any mention of the train's retry or stop behaviour; none became false). Also read `intent.md`, the diff of the README, `landing.py` and the two test files, and `git status`.
