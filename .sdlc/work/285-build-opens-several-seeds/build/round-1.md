`/sdlc-factory:build` now opens several register ids as one change behind its one question, and it runs a repo's `worktree_setup` after the yes instead of refusing that repo. The repo's full gate passed on the final code. The files the change touches pass their tests (582), and ruff check and format are clean. Nothing is committed.

**What it does now**
- **`seed <id> [<id> …]`** takes a group. Repeated ids count once and the order is kept. The first id (the lead) names the folder, and every later command takes the lead alone, so the skill's command shapes didn't change. `entry.md` holds every entry, and that file is the group's only record.
- **Refusals:** `seed` refuses the whole group and writes nothing if any id isn't an open seed or a free nit, has a bad `Issue:` line, is already in another seed's folder, or contains `;`. It also refuses if the lead's folder already holds a different group.
- **Setup before the yes:** `seed`, the spec draft, `start` and `--discard` never run `worktree_setup`. `seed` and `start` only name it, and the question says `set up by running \`<command>\` from the main checkout`. The preview adds a `Worktree setup:` line. The question for one seed with no setup is word for word what it was.
- **Nits:** `start` refuses drafts that leave one of the group's nits off the `Nits taken in:` line. Ids are matched whole, so `…-34` doesn't count as `…-3`.
- **`open-seed`:**
  - It refuses under autopilot.
  - Before running `new`, it refuses if the group or the setup command changed since `start` showed them, or if any member was taken in the meantime. It only reads `nits` when the group has one.
  - It runs setup once, from the main checkout. A `setup` marker in the seed folder stops a rerun from running it twice, and a failed setup is reported without stopping the opening.
  - It writes the intent's `idea:` (one id bare, several as a list), `fixes:` and `closes:`, plus `origin: host` when any entry came from a host.
- **`sdlc.py nits`** gives each nit a `taken_by` field: the open change that takes it on a `Nits taken in:` line or a held `Retire` line. `building` is unchanged.
- **Skill and docs:** the build skill, `AGENTS.md`, the factory README and `docs/REFERENCE.md` say all of this. `AGENTS.md` now names `open-seed`'s setup run as the one host command the factory runs outside `_run_check()`, which the spec flagged as a policy change for you to approve.

**Tests added:** every test the spec names, in `tests/test_factory_seed.py` and `tests/test_nits.py`, each seen failing before its fix. The test register gained two nits. One existing assertion changed because R6 adds keys to `shown`, and the `setup` refusal case was removed as R4 requires.

**Two problems found and fixed during the build:** my first full-gate run had 35 failures. My new helper was named `_still_open`, a name `factory.py` already used, so it broke the evidence reader; it's now `_group_closed`. And one `AGENTS.md` line went over the 100-column limit.

**`plan.md`** has an "As built" section listing where the build departed from the plan. No `checks.md` and nothing in `notes.md`.

- DECISION: [default] Read `worktree_setup` from the base branch's committed config, not from `sdlc.py config`? Going ahead with the base branch unless told otherwise.
  - OPTION: base branch's committed config — `seed`, `start` and `open-seed` all read one source, and `open-seed` still runs only `status` before `new`, as the existing test requires; an uncommitted edit to `config.toml` isn't seen until it's committed
  - OPTION: `sdlc.py config` (the working tree) — matches R6's word "current"; costs an extra `sdlc.py` call in `open-seed` and breaks `test_open_seed_refuses_a_seed_taken_since_shown`'s `ran == ["status"]`, which the spec says must still pass
  - WHY: the spec requires that test to pass unchanged, and the factory's other host commands are read from the base branch the same way (`_base_command()`)

- PERSON: run `/sdlc-factory:build <idea> <idea>` for a Tier 2 in a scratch host whose `worktree_setup` writes a marker (this pays for a spec-writer run), and `/sdlc-factory:build <nit> <nit>` for a Tier 1; check the question, the marker written once, and the intent's lines, the maintainer
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_seed.py tests/test_nits.py tests/test_skills.py tests/test_feature_map.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 285 2>&1 | tail -8
