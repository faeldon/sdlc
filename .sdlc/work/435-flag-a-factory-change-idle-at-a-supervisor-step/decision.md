DECISION: READY

**Why:** All five reviewers passed in round 1, with no Critical, High or Required finding open. The gate is green (`./check.sh`, exit 0). Every requirement R1–R15 has a test, or a `checks.md` section for the pieces only a revert could fail. The build follows the approved spec. The two code nits are minor and are filed below.

**Open items:** None. The code reviewer's two nits are in the code review's Notes, not in `notes.md`, so they are not UNDONE items.

**Decisions to confirm:**
- SETTLED: D1: Spec R11 says `status` prints a Stalled section, and the code reviewer confirmed the layout. Other sections that are sometimes empty are already left out when empty, as the Gate queue section is.
- SETTLED: D2: Spec R13 asks the land skill only to "say the same" as the build skill and to carry a `Bash(...)` rule for `sweep`. Naming `/sdlc-factory:build NNN` fits that. `test_land_runs_the_train_unattended` keeps land to the commands it runs itself, and the skills tests passed.
- SETTLED: D3: The spec's Design says each writing command records its owed state as it ends. The code does this in `run_command()`, which `main()` calls. The code reviewer called out that the record is written before the lock is released. `test_a_running_step_holds_its_busy_lock` and `test_each_writer_leaves_the_owed_record` pass.
- SETTLED: D4: It repeats D1's default: the section appears only when it holds a change. Spec R11 and the code reviewer both agree.

**For the person at ship:**
- Look first at `plugins/factory/scripts/factory.py`: `run_command()`, `_busy()` and `owed_by()`, then `sweep`.
- Next, look at `scripts/sdlc.py`: `stalled_of()`, `busy_held()` and the `column()` order, with Stalled right after Needs you.
- No published interface needs the person's approval beyond what the spec's *Contracts touched* names. That list covers `status --json`'s new `stalled` field, which the spec names as built, and the board's new column.
- The person's own checks, since they need a live run, are the three in the spec's *Verification*.

- IMPACT: minor — someone holding the previous release can now see a factory change idle at a supervisor step. It appears in `/sdlc:status`'s Stalled section, the board's Stalled column and the new `factory.py sweep` command, and `status --json` gains a `stalled` field.

notes.md doesn't exist, so there are no UNDONE items to carry.
