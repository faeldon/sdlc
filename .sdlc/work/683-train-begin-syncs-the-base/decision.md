DECISION: READY

**Why:** Every requirement R1–R13 has a test, or a `checks.md` check, that would fail without it. The builder showed each test failing under a deliberate break. All five reviewers returned PASS with no Critical, High or Required finding, and the round gate is green. The new `pull-base` adds no pull logic of its own and sits in none of `READ_ONLY`, `ALLOW_RULES` or `OWN_SCRIPT_CMDS`. Begin pulls only after the under-way and `--by` checks, and only under `land = "pr"`.

**Open items**
- None. The six nits (code, test and docs reviewers) are filed as `minor` in `findings.md`. They are cosmetic: a double read of `pull`, two test-naming and matching points, and three long docs lines.

**Decisions to confirm**
- There is no `decisions.md`, so no blocking decision and no open default.

**Person's steps**
- The one live run the builder names (R10, R12) is a person's step. It adds to tests the repo already runs: `test_land_check_lets_a_base_only_behind_through`, `test_a_base_the_pull_leaves_is_refused_with_its_why[dirty main]` and the autopilot test cover the same behaviour. It doesn't stand in for a test the repo could run.

**What the person should see at the landing**
- SHOWN: Begin may pull commits the landing question's preview never showed, such as a teammate's change to `.sdlc/config.toml`. The spec names this as a known limit. `_covered()` re-asks about a changed `land_deploy` or `close_cleanup` before close runs it.
- SHOWN: land-check's preview now has a line saying the base is behind and that `train --begin` pulls it first. It repeats pr-check's `do`, so it also names `git pull --ff-only`.
- SHOWN: The builder added one thing beyond the spec. A begin refusal that comes from leaving every change out also carries `pull` in its JSON.
- SHOWN: `plan.md` is an unfilled scaffold, which is allowed for a factory build.

- PERSON: On a host with `land = "pr"` and a teammate's commit on the remote's base, run `/sdlc-factory:land` with this build. The preview should say the base is behind and that begin pulls it. After the yes, begin should report `pulled …` and the train should begin. With the main checkout dirty instead, begin should refuse on `base branch` with the pull's `left` line. The maintainer runs this.
- PERSON: Run `sdlc.py run-cases` for `plugins/factory/skills/land/`. It is a paid run, and the land skill's text changed. The maintainer runs it.

**For the person at ship**
- Start with `scripts/closing.py: _base_line()` and `plugins/factory/scripts/train.py: _train_begin()`. Both are sensitive paths. Then read `landing.pr_refusals()` and `sdlc.py cmd_pull_base()`.
- The change publishes one new CLI command, `pull-base`. The approved spec names it in R1, so it is named here with no look. `closing.pull_base()` itself is unedited.

- IMPACT: minor — `sdlc.py pull-base` is a new command, and a train or landing whose base is only behind now goes ahead where it used to refuse. Nothing existing is renamed or removed.

No `notes.md` exists, so there are no undone items. The builder named no irreversible paths, so there are no recovery lines.
