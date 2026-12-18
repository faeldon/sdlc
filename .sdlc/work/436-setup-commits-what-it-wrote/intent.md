---
id: 436
slug: setup-commits-what-it-wrote
tier: 2
impact: minor
stage: shipped
created: 2026-12-18
opened: 2026-12-18T03:21Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-1
depends_on:
serves: [O1, O3]
origin: self
---

# 436 — Setup commits what it wrote behind its one yes

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

In the person's words (2026-12-18-1): "I often keep forgetting to commit after a setup run where the
setup has changed some files. Can we change the rule such that when the setup has run, it will ask
to make those changes at the same time and also commit it to the repository? So just one yes and I
don't have to type git commit when a setup is done."

Today `/sdlc:setup` writes after its one yes (`skills/setup/SKILL.md`, Step 4's WAIT and Step 5)
but never commits. Its opening says "it never commits: the pipeline can't ship its own setup,
because it needs the setup first", and its *Out of scope* says "Committing, pushing, or opening an
issue. The human commits". Step 6 ends by printing a command for the person to run:

- `git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"`, or
- `git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"` after a
  refresh or a reset.

A forgotten commit leaves the main checkout dirty with `.sdlc/setup.json`, the config and the docs.
Other steps then refuse on it:

- `inbox-commit` (`cmd_inbox_commit()`), which refuses anything else uncommitted in the main
  checkout;
- `release`, through `_release_refusals()`;
- `/sdlc:triage`'s commit;
- the next refresh's own `readiness`, which lists the same paths again as `uncommitted`.

The setup commit is the one step left in the core pipeline that the plugin tells the person to
type, and the one most easily forgotten, because nothing after it asks for it until something
refuses.

## Outcome

- Setup's WAIT names the commit: the question says the files and edits are written and then
  committed as `Set the repo up for the sdlc plugin` (or `Refresh the sdlc setup for <version>`).
  Its yes covers both. No second question is asked.
- After the yes and the write, a script command commits exactly the paths setup wrote this run,
  `.sdlc/setup.json` among them, and nothing else in the checkout. It does so on the base branch,
  in the main checkout, with the repo's `git.attribution` as every commit the plugin makes has it.
  It never pushes.
- It refuses, committing nothing and saying why, when:
  - the main checkout isn't on the base branch (`trunk_refusal()`);
  - a path it would commit holds staged changes that setup didn't write;
  - the repo has no base branch yet.

  After a refusal, Step 6 prints today's `git add … && git commit` line as the fallback.
- `/sdlc:setup`'s `SKILL.md` drops "it never commits" and the *Out of scope* line, and says
  instead that it commits only its own paths after its yes. Its `allowed-tools` gains the one rule
  for the new command, written exactly as the skill runs it.
- Tests cover:
  - a setup on a fresh scratch repo committing exactly its paths and leaving an unrelated dirty
    file uncommitted;
  - a refresh committing only the changed paths;
  - each refusal, with nothing committed;
  - the commit carrying no agent attribution.
- `tests/test_adoption.py` (`new` to close in a scratch repo) still passes with the commit made by setup rather than
  by hand. `./check.sh` passes, and `sdlc.py drift` reports nothing here.
- **Moves O1:** a new repo reaches its first change with no hand-typed commit between setup and
  `/sdlc:intent`.
- **Moves O3:** a setup run stops its person once, at its one question, and never again for a
  commit.

## Adds or removes

It adds one commit step to setup, a script command (or a flag on `record`) that commits the paths
setup wrote, and it removes the hand-typed commit line from Step 6's normal path. Nothing underneath
can be removed instead, because the commit has to happen somewhere. The old reason for leaving it
to the person ("the pipeline can't ship its own setup") is about `/sdlc:ship`, which needs a change
folder. It doesn't stop setup from committing its own paths directly, as `inbox-commit` already
commits the register on the base branch with no change folder.

## Affected

- **Area:** setup (core skill and script).
- **Files & components:** `skills/setup/SKILL.md` (its WAIT, Step 5, Step 6, *Out of scope*,
  `allowed-tools`), `skills/setup/drafts.md` if it words the commit, `scripts/sdlc.py` (the commit
  command, beside `cmd_record()`, reusing `trunk_refusal()` and the attribution the other commits
  use), `README.md` and `docs/REFERENCE.md` where they say setup leaves the commit to the person,
  `tests/test_skills.py` (the WAIT and rules), `tests/test_adoption.py`, and a new test for the
  command.
- **Downstream:** every host that runs `/sdlc:setup`, first time or after an update. The setup
  commit's subject is the one hosts already use, so a host's history reads the same.
- **Contracts:** a skill's WAIT step, what it approves (always Tier 2 by the process doc). An
  `allowed-tools` rule for a command that writes must stay behind the WAIT, never granted to run
  unasked. Nothing public names the agent (no `Co-Authored-By:` or session trailer). The tests in
  "Only the named steps push" must still pass: no push is added.

## Constraints

- The commit holds only setup's own paths, never `git add -A`. A person's unrelated work in the
  main checkout stays uncommitted and untouched.
- No push, ever. Only `/sdlc:publish`, close and release push.
- The one yes is still one yes. The commit is part of what it approves, never a second question.
- A refusal never leaves a half-commit: either every path is committed or none is.
- Works the same on Windows (`tests/test_windows.py`).

## Open questions

- ~~A new command (`sdlc.py setup-commit`), or a `--commit` flag on `record`, which already knows
  the paths setup wrote?~~ Resolved: a new command, `setup-commit`, with a read-only `--check` (spec R1, R6).
- ~~On a repo with no commit yet (a fresh `git init`), does setup make the first commit, or refuse
  and print the line?~~ Resolved: it refuses and prints the line (spec R4 b).
- ~~When a path setup wrote also holds the person's own uncommitted edits from before the run (an
  existing `AGENTS.md`, say), does it commit the whole file, or refuse?~~ Resolved: it commits the whole file, `--check` showing the existing diff in the question's preview (spec R6).
- ~~Should `uninstall` commit its removals the same way, for symmetry, or stay as it is?~~ Resolved: it stays as it is, out of this change's scope.
