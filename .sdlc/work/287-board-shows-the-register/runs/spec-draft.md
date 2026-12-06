---
id: 287
slug: board-shows-the-register
kind: spec
created: 2026-12-06
updated: 2026-12-06
---

# 287 — The board shows the register and the seeds being drafted · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. `/state.json` carries `register`, built by one call to `sdlc.next_up()` on the main checkout,
    with the open changes `status` passes it (`analyze(root)["open"]`). It holds:
    - `count`: the sum of `next_up()`'s `themes` counts. That is every ready or waiting idea and
      bug no open change builds, plus every open nit.
    - `groups`: `next_up()`'s `all`, in its order.
    - `next`: `next_up()`'s first item, or null with none.

    `test_the_register_is_status_s_ranking` in `tests/test_board.py` builds a register with a
    high-priority bug, a plain idea, a waiting idea, two nits and two themes. It asserts that the
    state's `count`, `groups` and `next` equal what `next_up()` returns for the same repo. The test
    fails if the board ranks, groups or counts on its own.

R2. Each seed row `next_up()` builds (in `items`, and so in `all`) also carries `severity` (a
    bug's `Severity:` word, else null), `priority` (`entry_priority()`), `after` (the entry's
    `After:` titles) and `issues` (already there). Each nit row in `all` also carries `cost`,
    `issues: []` and `after: []`. These fields only add data: `status`'s and `status --all`'s
    printed text stays byte-for-byte the same, so the existing status tests pass unedited.
    `test_next_up_rows_carry_their_entry_lines` in `tests/test_sdlc.py` asserts the new fields on
    a bug with `Severity:`, `Priority: high`, `Issue: #12` and `After:`, and on a nit with
    `Cost: S`.

R3. Each group in `next_up()`'s `all` gains `waiting`: the theme's waiting seeds, each with `id`,
    `title`, `kind`, `age_days`, `issues` and the `after` titles it waits on, in register order,
    and no `command`. Build's seed path refuses a seed missing from `status`'s items, and a
    waiting seed is one. `status --all` prints nothing new for them. The test from R1 asserts that
    the waiting idea shows up only under its theme's `waiting`, with its `After:` title, and that
    the number of rows across every group's `items` and `waiting` equals `count`.

R4. `/state.json` carries `seed_drafts`: one card for each folder under the main checkout's
    `.sdlc/reports/seeds/` that holds an `entry.md` and no `opened` file. A card holds `seed` (the
    folder's lead id), `ids` (the ids `entry.md` holds, in order), `title`, `tier`, `state`,
    `since` and `problems`. A folder without `entry.md` shows nothing, as `factory.py`'s
    `_other_folders()` skips one. A folder with `opened` also shows nothing, because the change it
    opened now has its own card. `test_a_seed_folder_shows_a_card_until_it_opens` creates a folder,
    checks the card, adds `opened` and checks the card is gone, then removes the folder and checks
    it stays gone.

R5. A card's `state` is exactly one of the following, by the rules
    `factory_records.specifying()` already applies to a change's spec:
    - `intent`: no `intent.md` yet.
    - `specifying`: a Tier 2 whose newest `runs/spec-writer.sessions` id has no
      `runs/costs.jsonl` row, and whose sessions file was written less than
      `factory_records.AGENT_TIMEOUT` ago. `since` is that file's mtime.
    - `waits`: a Tier 1 with its `intent.md`, or a Tier 2 with `runs/spec-draft.md` and no
      session running.
    - `undrafted`: a Tier 2 with neither a running session nor a draft.

    `test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits` covers each state,
    including a session past `AGENT_TIMEOUT` with no row, which reads `undrafted` and never
    `specifying`.

R6. A card's `title` is the draft intent's `# NNN — <title>` heading. Without one, it is the
    lead entry's heading title from `entry.md`. Its `tier` is the draft's `tier:` frontmatter
    line, read as text and never through YAML. A file in the folder that won't read becomes one
    line in the card's `problems` and never fails the request. The tests from R4 and R5 cover a
    draft with a heading, one without, and an unreadable `intent.md`.

R7. Every reader of a seed folder lives in `scripts/factory_records.py`, with its paths under
    `factory.py`'s own names: `SEEDS`, `SEED_ENTRY`, `SEED_OPENED`, `DRAFT_TITLE_RE` and
    `ENTRY_TITLE_RE`. `test_every_shared_name_is_the_factorys` then pins these with no edit. No
    other core file spells `seeds/`, `entry.md` or `opened` (the existing name checks in
    `tests/test_modules.py`, extended to these names). `test_the_seed_reader_is_a_pinned_copy`
    runs `factory_records`' reader and `factory.py`'s `seed_ids()` and `_seed_draft()` on the
    same sample folders. It asserts they agree on ids, title and tier.

R8. The board stays read-only and local. With seed folders and a register present:
    - It serves the same four GET routes and refuses every other method.
    - `/file` still serves nothing outside an open change's folder, so a path into a seed folder
      gets 404.
    - Every file under the repo is unchanged after `/state.json` is read.

    `test_the_board_writes_nothing` and `test_file_never_leaves_an_open_change_s_folder` are
    extended to run with a seed folder and a register in the repo.

R9. The page shows `register.count` in its header as a button. Clicking it opens the seeds view
    in the existing drawer (dialog, scrim, focus kept inside, closed by × or Escape). The view
    lists each group's theme, then its rows, then its waiting seeds:
    - A row shows its kind, its severity or cost, its priority, its age, its `Issue:` and
      `After:` lines and its command.
    - The row whose `id` is `register.next.id` is marked, and `next` is also named at the top of
      the view.
    - A group's own `command` follows its rows.

    Seed cards render in the Designing column with their ids, title, state and, while
    `specifying`, the time elapsed since `since`. Every node is built with `textContent`. In
    `tests/test_board.py`:
    - `test_the_page_is_self_contained_and_never_parses_data_as_html` still passes.
    - `test_the_seeds_view_and_seed_cards_are_built_from_the_state` reads `board.html` and finds
      the header button, the view builder reading `register.groups`, `waiting` and `next`, and
      the seed-card builder reading `seed_drafts`.

    When Playwright is installed, `test_board_browser.py` gains a case that clicks the count and
    finds the marked row.

## Design

**Assumptions, checked in the code.**
- The board is `scripts/board.py` and `scripts/board.html`, loaded by `sdlc.py` and bound to
  its globals.
- `state()` rebuilds everything on each poll.
- The register's ranking is `next_up()` (`scripts/sdlc.py`) with `_next_themes()`'s grouping,
  which `status`, `status --all` and `status --json` all print.
- A seed group's private folder is `.sdlc/reports/seeds/<lead>/` in the main checkout, created by
  `factory.py seed`. It holds:
  - `entry.md`: the group's entries.
  - `intent.md`: the draft.
  - `spec.md`: the scaffold.
  - `runs/spec-writer.sessions`: each id appended before the session starts.
  - `runs/costs.jsonl`: one row when a session returns figures.
  - `runs/spec-draft.md`: the draft.
  - `shown`, `opened` and `setup`.
- `open-seed` writes `opened` the moment `new` has made the change, then removes the folder last.
  `seed --discard` removes the folder.

**The register (R1–R3).** `board.state()` gains one step: `register = _register(root, home, cfg,
now)`. It calls `sdlc.next_up(home, cfg, sdlc.analyze(root)["open"], today)` and returns
`{count, groups, next}`. The call sits in a `try`, as `_entry()`'s `read()` does: an exception
becomes `{"problem": "the register couldn't be read: …"}`, which the page shows in place of the
count. The board adds no ranking, filtering or ordering of its own. It only reshapes `next_up()`'s
output.

`next_up()` changes in two additive ways:
- Its `seed()` row builder adds `severity`, `priority` and `after`.
- `_next_themes()` adds `cost`, `issues` and `after` to its nit rows, and a `waiting` list to
  each group, built from the `pending` entries it already receives (filtered by theme, in
  register order).

`cmd_status`'s `line()` and its `--all` loop print none of the new fields, so the terminal output
doesn't move. `status --json`'s items gain the same fields. Autopilot reads only `id`, `group`,
`rule`, `label`, `kind` and `theme` from them (`cli_status`'s comment), so nothing it reads
changes meaning.

**Seed cards (R4–R7).** `factory_records.py` gains a section, "a seed's private folder":
- **Constants**, copied under `factory.py`'s names: `SEEDS = REPORTS / "seeds"`,
  `SEED_ENTRY = "entry.md"`, `SEED_OPENED = "opened"`, and `ENTRY_RE`, `DRAFT_TITLE_RE` and
  `ENTRY_TITLE_RE`.
- **`seed_draft(folder) -> dict | None`**: returns None without `entry.md` or with `opened`.
  Otherwise it returns `{seed, ids, title, tier, state, since, problems}`:
  - `ids` come from splitting `entry.md` at each `ENTRY_RE` heading, as `seed_entries()` does.
  - `tier` is the `tier:` line of `intent.md`'s frontmatter, as text.
  - `state` follows R5's order, reusing `SPEC_SESSIONS`, `SPEC_DRAFT`, `COSTS`, `_json_rows()`
    and `AGENT_TIMEOUT`. `specifying()` stays as it is, because a change's reading must not move.
  - The `now` used for the timeout comes from the caller, as `park()` takes its deadline.
  - Any `OSError` or `UnicodeDecodeError` becomes a `problems` line.
- **`seed_drafts(home, now) -> list[dict]`**: lists `home / SEEDS` sorted and keeps each non-None
  `seed_draft()`.

The module stays pure: it reads disk, starts no subprocess and imports no `sdlc`.

`board.state()` adds `"seed_drafts": sdlc.factory_records.seed_drafts(home, now)`. The cards
don't pass through `column()` or `needs_of()`, which judge changes: the page places every seed
card in Designing. `status` is unchanged, because the intent asks only for the board.

**The page (R9).**
- The header's `#totals` row gains a button with the count. Clicking it fills the drawer through
  a new `seedsView(register)`, built with the page's `h()` helper, which sets text only.
- The drawer's file nav and raw toggle stay hidden in this mode.
- A seed card is a new `seedCard(d)` whose class is the Designing card's, with a "seed" badge. It
  has no click-through, because `/file` serves only open changes' folders.
- The elapsed time while `specifying` is computed from `since` and the state's `at`, as the step
  track does.

**Edge cases.**
- With an empty register, `count` is 0 and the button still shows, opening a view that says
  "no open seeds".
- A register `next_up()` can't read is a `problem`, never a 500.
- A seed folder between `opened` and its removal shows nothing.
- A Tier 2 whose spec-writer died without figures reads `undrafted` once `AGENT_TIMEOUT` has
  passed, and never stays `specifying` forever.
- **Known limit:** a `--revise` or `--recheck` resumes the same session id, which already has a
  cost row. While one runs, the card reads `waits` over the previous draft (see the questions).
- A board run from a worktree reads the main checkout's folders (`main_root()`), as the factory
  writes them.

**Docs.** These are context docs, so ship's `context` lists them:
- README's and `docs/REFERENCE.md`'s *The board* say the header counts the register and opens
  the seeds view, and that a seed being drafted shows in Designing.
- AGENTS.md's factory paragraph adds the seed folders under `.sdlc/reports/seeds/` to what core
  reads of the factory's files, for the board.

## Contracts touched

- **The board writes nothing, serves `127.0.0.1` alone, and is in neither `READ_ONLY` nor
  `ALLOW_RULES`.** The design adds no route, no write and no permission. `next_up()` is
  read-only by its docstring: it reads the register, the direction doc, the factory's enabled
  flag and, only when a milestone or a dangling `After:` needs it, history. R8 pins this.
- **Core never runs `factory.py`, and reads its files only through `factory_records.py`'s copies,
  pinned. No other core file names a record.** Every seed-folder name and parser goes into
  `factory_records.py` under the factory's names, so `test_every_shared_name_is_the_factorys` pins
  them, and a behaviour test pins `seed_ids()` and `_seed_draft()` (R7). AGENTS.md's list of what
  core reads gains the seed folders: this is a map update that keeps the map true, not a policy
  change.
- **`factory_records.py` is pure.** The new readers take `now` from the caller and only read
  files.
- **The page builds every node with `textContent`.** Seed text is the person's draft or an
  agent's output, so it is untrusted. It reaches the page only through `h()`, and the sink test
  stays green (R9).
- **One register reader, `inbox_entries()`; one ranking, `next_up()`.** The board calls
  `next_up()` and nothing else on the register. "Release, publish and measuring never read the
  register" is untouched, since the board is none of those.
- **The status ↔ board rule (`column()` is shared).** It is unchanged. Seed cards aren't changes
  and never enter `column()` or `needs_of()`, so `status` and the board still agree on every
  change.
- **Windows.** Every new read passes `encoding="utf-8"`. There's no platform import and no
  subprocess.
- **The factory's seed path writes only its private folder.** Unchanged: this change edits
  nothing in `plugins/factory/`.

## Alternatives rejected

- **Ranking or grouping in the board or the page.** That would be a second ranking that drifts
  from `status`, against the intent's one constraint.
- **The board calling `sdlc.py status --json` or `factory.py seed`.** That starts a subprocess
  per poll for data already in the process, and running `factory.py` breaks the core/factory
  boundary.
- **A running-marker file or lock written by `factory.py agent --task spec`.** It would show a
  resumed spec-writer exactly, but it widens the factory's writes and needs a pinned copy of a new
  record. It was left out because the costs-row rule `specifying()` already uses covers the first
  draft, the case the intent reports. It is offered as a follow-up below.
- **Serving a seed folder's files through `/file`.** That widens the one route that reads files
  to private, untrusted drafts the intent didn't ask to open. The card shows state, not content.
- **Listing waiting seeds in `status --all` too.** That's a terminal change the intent didn't
  ask for. The data goes in `next_up()`'s output, and only the board prints it.
- **Caching `next_up()` per base-branch tip, as typical times are cached.** The register lives
  in the working tree, not at the tip, so a tip-keyed cache would go stale. `status` makes the
  same call on every run.
- **Seed cards in Needs you while a draft waits.** The person's yes is asked in the session that
  drafted it, not from the board. `needs_of()` would also have to learn about non-changes. The
  card's `waits` label says it instead.

## Verification

```bash
./check.sh
uv run --group dev pytest -q tests/test_board.py tests/test_modules.py tests/test_sdlc.py -n auto
uv run --group dev pytest -q tests/test_board_browser.py   # skips without Playwright's Chromium
```

Healthy output:
- `check.sh` ends green: ruff, the format check, the suite and `claude plugin validate --strict`.
- The new tests in R1–R9 are listed as passed.
- The browser test passes, or skips and names the missing library.

Only you can run these checks:
- Run `uv run --quiet --script scripts/sdlc.py board` from the main checkout. The header shows a
  count equal to the total of the themes `status` prints. Clicking it opens the drawer, which
  lists the same groups and order as `sdlc.py status --all`, the waiting seeds under their
  themes, and a mark on the line `status` lists first.
- Run `/sdlc-factory:build <a Tier 2 register id>`. While the spec-writer runs (a paid run), a
  card in Designing says the spec-writer is running, with its elapsed time. Once the draft is
  back, it says the draft waits for your yes. Answer no and run `seed <id> --discard`: the card
  is gone on the next poll. Run it again and answer yes: the seed card goes and the change's own
  card appears.

