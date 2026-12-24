DECISION: READY

**Why:** Every requirement R1 to R11 is covered by the budget test, the guards test, the commands test, or a `checks.md` section. The round 2 gate passed, and all four code, docs, test and behaviour reviews are `VERDICT: PASS`. No script, status skill or land skill changed, and no Critical or High finding is open. The only departure from the spec is D1's comparison base, which is a check mechanism and not a requirement.

**Open items:** none. Every round 1 change was made in round 2. The reviewers left three nits:
- docs: `orienting.md` should say the four reads come on top of the report.
- docs: the land skill still points to `orienting.md` for "land now or wait", which now only points on.
- test: two `checks.md` details, a piped `git` failure and the `$` and redirect use.

None of these is a Critical or High finding.

**Decisions to confirm:**
- CONFIRM: D1: The two diff-based checks compare against `"$SDLC_BASE"` and not `git diff --merge-base main`, as `docs/REFERENCE.md` advises for a train. That keeps them correct when a landing stacks this change on another. `precheck` holds them and the landing runs them, so the person's yes there is enough. The behaviour reviewer saw `$SDLC_BASE` empty in its own session and reran the diff with `git merge-base`. It got the same single file, `tests/test_skills.py`.

D2 is a `finding` line. It is neither a blocking decision nor a default, so I give it no line.

**What the person should see at the landing:**
- SHOWN: D2: Step 1 no longer says to show the permission mode or `[ui]`'s `serve` and `paths`, and `start`'s `preview` prints neither. They appear only under `show the details`, so a yes can approve a dev server that was never on screen. The spec's Design allows this cut.
- SHOWN: `SKILL.md` is 31,466 bytes against a ceiling of 31,500, so it has almost no room to regrow. The build skill's eight files total 58,167 against 62,500, and `orienting.md` is 2,521 against 6,000.
- SHOWN: The round 2 code reviewer ran no tests and saw no `git diff`, because memory was short. The test reviewer ran the four new and changed tests, and all passed. The behaviour reviewer ran 149 tests, which passed.

**A check only the person runs:**
- PERSON: Start a second session with `claude --plugin-dir` on this worktree and run `/sdlc-factory:build` on a small change up to its question, then answer `no`. The maintainer runs it.
- PERSON: After a context summary in that session, check that the shorter `orienting.md` is printed whole and the next update has the three parts of `/sdlc:status`'s layout. The maintainer runs it.

Neither stands in for a test the repo could run. `test_supervisor.py` and the new tests already pin the file and the hook.

**For the person at ship:** Look first at `plugins/factory/prompts/orienting.md`, which is now four short sections. Then look at the cut `plugins/factory/skills/build/SKILL.md` and its side files, then the new tests and lowered `FACTORY_BUDGETS` in `tests/test_skills.py`. No published interface changed.

- IMPACT: patch — the supervisor's prompt and the build skill's prose are shorter, with every guard, command and WAIT kept and nothing newly possible or required.

`notes.md` has no unticked items, so there are no `UNDONE` lines.
