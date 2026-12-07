Change 306 is built and left uncommitted on its branch: status no longer points at a build command that a seed draft would make refuse, and a theme's group now takes its bugs and nits as well as its ideas. The named tests pass (46 of 46) and lint is clean.

**What changed** (plan.md written first, since this Tier 1 change touches five files):
- **A seed held by a draft:** `next_up()` now reads the draft folders under `.sdlc/reports/seeds/` once and passes them to `seed_command()`.
  - A seed held by another lead's draft gets the line `held by seed <lead>'s draft` instead of a command, whether the factory is on or off.
  - A draft's lead, on its own line, names the draft's whole group (`/sdlc-factory:build <lead> <other ids>`). That is the one call the factory's `seed` accepts again; with the lead alone it refuses with "folder holds another group".
  - An opened draft is ignored, and every other line reads as before.
- **A theme's whole group:** `_next_themes()` lists the theme's ideas and bugs in rank order, then its nits. It leaves out anything a draft holds and any nit an open change has already taken in. The group is offered once at least two entries are left and at least one is an idea or bug to lead it.
- `status --all` now labels the group line `(the theme as one change)` instead of `(its ideas as one change)`. `docs/REFERENCE.md` and a comment in `scripts/board.html` say the same.

**Tests**
- In `tests/test_next_up.py`:
  - `test_a_seed_another_draft_holds_names_its_draft` covers a held seed, a lead's whole group, an opened draft and a lead whose draft holds only itself, with the factory on and off, plus an ignored `.sdlc/work/`.
  - `test_a_themes_group_takes_its_bugs_and_nits` checks the order (bug, idea, nit), that one idea plus a nit is offered, and that a theme of nits alone or a single idea is not.
  - `test_a_themes_group_leaves_out_what_is_taken` checks that drafted seeds and nits, and a nit an open change takes in, are left out.
  - I watched all three fail before the code and pass after.
- In `tests/test_factory_seed.py`, `test_status_names_a_seeds_draft_where_seed_refuses_it` ties status's copy to the factory's real `cmd_seed()` checks. It refuses the seeds status says are held and accepts the group status names. It was filtered out of my red run, so I never saw it fail before the code (the `held by seed` wording didn't exist yet).
- Three existing tests were updated:
  - Two theme tests now expect the nit in the group and the new label.
  - `test_status_all_offers_a_theme_s_ideas_as_one_change` used to assert that one idea plus a nit is not a theme group. That contradicts this change's intent, so I turned the assert around. It is the first decision below.

I also ran the full gate through `factory.py check 306` and it exited 0. It ran in the background with its output piped, so it isn't cited below; the script's own gate record is the result to rely on.

plan.md matches what was built. Nothing was left in `notes.md`.

- DECISION: [default] Offer a theme's group when it has two or more entries, at least one an idea or bug (so one idea plus one nit counts). Going ahead with this unless told otherwise.
  - OPTION: two or more entries, one an idea or bug — matches the intent's "all its entries"; flips the old test that said an idea and a nit are no group
  - OPTION: two or more ideas or bugs, nits added on top — keeps the old rule exactly; a theme with one idea and its nits is never offered as one change
  - WHY: the intent says a theme could be offered as one change with all its entries, and a group of nits alone already has its own nits line
- DECISION: [default] A draft's lead, on its own line, names build with the draft's whole group (`/sdlc-factory:build <lead> <held ids>`). Going ahead with this unless told otherwise.
  - OPTION: name the draft's whole group — the one call `seed` takes again, so the line never points at a refusal
  - OPTION: name the lead alone, as before — `seed` refuses it because the lead's folder holds another group
  - WHY: Moves O3, never point the person at a command that would refuse

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_next_up.py tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it tests/test_factory_seed.py::test_status_names_build_only_where_seed_takes_it
$ uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py
