---
id: 626
slug: groom-takes-themes-and-ranking
kind: spec
created: 2026-12-27
updated: 2026-12-27
---

# 626 — The groom takes over the themes pass and asks the person to rank the unranked seeds · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. R1. A groom may set a bug's `Theme:` and `Priority:` lines, and nothing else of it.
   `_groom_refusals()` lets through a groom's update of a `[bug]` when the only lines that change
   are those in `retro.RERANK_KEYS`, the same lines `register_drift()` lets a retrospective change.
   It still refuses a groom that changes a bug's title, prose, tag or any other key line; that
   changes a nit at all; or that changes an entry an open change takes. Check:
   `test_a_groom_sets_a_bugs_theme_and_rank_alone` in `tests/test_groom.py`:
   - `Set <bug> Theme: drafts` with `--groomed` commits `Update <bug>; Groom register`, and the
     register holds the line.
   - `Set <nit> Theme: other` is refused, naming it a nit.
   - An `Update <bug>` that adds a `Theme:` and also changes a word is refused, naming it a bug.

   `test_a_groom_never_changes_what_it_must_leave` still passes unchanged.
2. R2. `sdlc.py groom` reports `themeless`: the id of every open idea and bug with no `Theme:` line
   that no open change takes (`taken_by` null) and that isn't tagged `[building]`, whether or not
   its code moved. Beside it, `themes`: each word the register's `Theme:` lines hold, nits'
   included, with how many entries hold it. Check: `test_groom_lists_every_themeless_seed`. An
   untagged idea that moved, one that didn't and an untagged bug are listed. A themed idea, a nit,
   a seed a change claims and a `[building]` one are not. `themes` counts a nit's theme.
3. R3. `sdlc.py groom` reports `unranked`: each seed that `next_up()` puts in the `decide` group
   (status's *Needs a decision*) and that has no `Priority:` line, in status's order. Each comes
   with its `id`, `title`, `kind`, `age_days` and `milestones`, the ids of the open milestones whose
   groups name it. Beside it, `open_milestones`: each open milestone's `id` and name, from the
   direction doc. Check: `test_groom_lists_the_unranked_as_status_does`:
   - The listed ids equal the `decide`-group items of `next_up()` with no priority.
   - An idea marked `Priority: med`, `low` or `high` is not listed. Nor is a bug, a milestone's
     first seed (ready), a waiting seed or a claimed seed.
   - A milestone's second grouped seed, which falls to the `idea` rule, is listed with that
     milestone's id.
4. R4. `groom` still writes nothing, its new parts included. Check: `test_groom_writes_nothing`,
   whose register gains a themeless idea and an unranked idea, passes on both backends as it does
   now.
5. R5. The groom's table proposes a theme for every id in `themeless`. The theme is a word `themes`
   already holds, the one closest to the entry. A new word, one word or a short kebab-case phrase,
   is used only where none fits, and the same new word for entries that share it. A seed whose code
   didn't move but that gets a theme gets a `keep` row showing the theme, rather than being counted
   in the line under the table. A seed being retired gets no theme. Check: `checks.md` section
   `## The groom proposes themes`, which greps `skills/idea/groom.md` for `themeless` and for the
   theme column of its table.
6. R6. The groom lists every `unranked` seed with its evidence and never proposes a priority. The
   evidence is:
   - the milestones that name it, or the open milestone it would fit, or none;
   - its cost and value as the entry and its cited code show them, `unknown` where they don't;
   - its age.

   The priority cell is left empty. The person gives `high`, `med` or `low` for any of them at
   `edit a row`, or leaves them. A `Priority:` line is written only where the person gave it.
   Check: `checks.md` section `## The groom never proposes a priority`, which greps `groom.md` for
   `unranked` and for the sentence that a priority is written only where the person gave it.
7. R7. Step 5 writes, for `--groom`:
   - the `Retire` lines first;
   - then a `Set <id> Theme: <theme>` line for each approved theme;
   - then a `Set <id> Priority: <word>` line for each priority the person gave.

   A reworded idea carries both lines inside its `Update` entry instead, since `edit_file()` refuses
   one id under two operations. Check: `test_a_groom_takes_set_and_update_lines_together` in
   `tests/test_groom.py`. One edit file with a `Retire`, an `Update` whose entry adds a `Theme:`,
   a `Set … Theme:` on another idea and a `Set … Priority:` on a third commits
   `Retire …; Update …, …, …; Groom register` with `Sdlc-Groomed: … updated=3 retired=1`. Also the
   `checks.md` section `## The groom proposes themes`, which greps `skills/idea/SKILL.md` for
   `Set <id> Priority:` beside `--groom`.
8. R8. The groom's question that records no edit offers `edit a row` on both backends, so a person
   can rank even when nothing else changes. The file backend asks
   `Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? (yes / edit a row / no)`.
   The issues backend asks
   `Record a groom of the register's issues that changes nothing? (yes / edit a row / no)`. The
   preview of each yes option also holds the unranked seeds with their evidence. Check:
   `test_idea_groom_asks_one_question`. Its `GROOM_QUESTIONS` hold both texts, and its preview
   words gain `the unranked seeds`.
9. R9. `--themes` is gone from `/sdlc:idea`: from its argument hint, its description, Step 0's
   argument order, and Step 2's, Step 3's, Step 4's and Step 5's themes parts. The
   `Bash(… sdlc.py status *)` rule goes with them, since the themes pass's `status --all` was its
   only command. Any argument starting with `--` that the skill doesn't take is refused, naming
   `--retire` and `--groom`. Checks:
   - `tests/test_skills.py`'s rule-use check and the idea skill's expected `allowed-tools` list,
     without the `status` rule;
   - `PREVIEW_NAMES["sdlc:idea"]` without `--themes`;
   - `checks.md` section `## The themes pass is gone`:
     `! grep -rn -e '--themes' skills/idea skills/status skills/bug` and
     `! grep -n 'idea --themes' docs/REFERENCE.md README.md scripts/sdlc.py`.
10. R10. `status` no longer prints the themes nudge. `THEMELESS_NUDGE`, its line and `next_up()`'s
    `themeless` key are removed, and `Themes:` still counts `(no theme)`. Checks:
    - `test_status_counts_the_themeless_under_themes`, reworked from
      `test_status_points_at_the_themes_pass_from_five_themeless`. Five themeless ideas and bugs
      print `(no theme)  5 (1 bug, 4 ideas)`, and no line names `--themes`.
    - The expected `next_up()` dict in `tests/test_next_up.py`, without `themeless`.
    - `checks.md` section `## The themes pass is gone`: `! grep -n 'THEMELESS' scripts/sdlc.py`.
11. R11. The docs name the groom where they named `--themes`:
    - `docs/REFERENCE.md`'s status paragraph drops the five-or-more line.
    - Its *Grooming the register* paragraph says the groom proposes a theme for every idea and bug
      with none, and lists the unranked seeds for the person to rank and never ranks them itself.
      It also says that `inbox-commit --groomed` lets a bug's `Theme:` and `Priority:` lines alone
      change.
    - `skills/status/SKILL.md` drops its five-or-more sentence and says the groom proposes themes.
    - `skills/bug/SKILL.md` says a bug filed without a theme gets one from `/sdlc:idea --groom`.
    - `README.md`'s groom bullet and `docs/PROCESS.md`'s groom node add themes and the ranking.

    Check: `checks.md` section `## The docs name the groom for themes`, which greps each file for
    the groom's theme sentence.
12. R12. A groom on GitHub issues sets themes and priorities through the same backend. Check:
    `test_a_groom_on_issues_sets_a_theme` in `tests/test_groom.py`, against the fake `gh`.
    `Set <bug> Theme: drafts` with `--groomed` writes that entry through `register_github`, and
    the groom record is written. A refused `Set <nit> Theme:` writes nothing on GitHub and no
    record.

## Design

**One pass, one question, one commit.** The groom keeps its shape:
1. facts from `sdlc.py groom`;
2. Explore agents on the moved seeds alone;
3. one table;
4. one WAIT;
5. one `inbox-commit --from <file> --groomed`.

It gains two parts in its facts and its table, and the themes pass is removed.

**The facts (`cmd_groom()`).** Beside `seeds` and `shared`, the JSON gains three parts.
- `themeless` (R2) is read from the same rows `cmd_groom()` already builds. Each is an idea or a
  bug, by `entry_kind()`, with no `entry_theme()`, `taken_by` null and not `is_building()`. Each
  row also gains `theme` and `priority`, as the entry holds them.
- `themes` is each `entry_theme()` across the register with its count.
- `unranked` and `open_milestones` (R3) come from one `next_up()` call on `analyze(root)`'s
  `holding`, as `status --json` and the board make it. `unranked` takes its items whose `group` is
  `decide` and whose `priority` is null. Its `milestones` are read from the direction doc's open
  milestones (`direction_items()`, `m["groups"]["seeds"]` matched by `ref_matches()`).

Reading the split from `next_up()` keeps the groom and status agreeing on what *Needs a decision*
means, with no second rule. Today that is the `idea` rule's items and the `low` rule's. Filtering
out any `Priority:` line leaves the `idea` rule's unprioritised seeds, but the code reads the group,
not the rule name, so a later change to `READY_RULES` carries through. `groom` stays read-only
(R4). `analyze()` and `next_up()` write nothing, which the board relies on already.

**The table (`groom.md`).** Its rows gain a `theme` column:
- a proposed word for each `themeless` id (R5);
- `—` for a seed that has one;
- `+<word>` where one is added.

A themeless seed whose code didn't move has a `keep` row of its own. Every other unmoved seed is
still counted in a line under the table, as now. Below the build groups comes a second table, *Needs
a decision* (R6). It has one row for each `unranked` id: its title, the milestone it is in or
would fit, its cost and value in a word each, `unknown` allowed, its age and an empty `priority`.

The milestone fit, cost and value are the supervisor's reading of the entry, its `cites` and
`open_milestones`. No extra Explore agent is sent for an unmoved seed, which keeps the groom's
agent cost bounded by the moved seeds (O5). A moved, unranked seed's agent already says what
building it touches. The person gives ranks at `edit a row`. The table is drawn again with each
given rank marked as the person's, and the one question is asked again, as `edit a row` already
works. The groom never fills the cell.

**The write (Step 5, R7).** Step 5 writes the edit file in this order:
1. each `Retire` line;
2. each `Set <id> Theme:` and `Set <id> Priority:` line;
3. each `Update <id>` with its entry.

A reworded idea's theme and priority go inside its `Update` entry, since `edit_file()` refuses an
id under two operations. Two `Set` lines for one id with different keys are fine: it refuses only a
key set twice. `register_file.plan_text()` and the issues backend's `plan()` already apply `Set`
lines (`SETTABLE` holds `Priority` and `Theme`). On issues, `labels_of()` already mirrors
`theme:<word>` and `priority:<word>`. Neither backend changes. Each set entry becomes an `Update`
in `_inbox_commit()`'s actions, so the subject is `Retire …; Update …; Groom register`. The
trailer's `updated=` counts them, as it counts any other update: the trailer's format is unchanged.

**The guard (R1).** `_groom_refusals()` keeps its order:
1. an entry being built is refused;
2. then a bug passes when `kept()`, as `register_drift()` defines it, is the same before and after
   once the lines in `retro.RERANK_KEYS` are left out, and is refused otherwise;
3. then a nit is refused as now;
4. then a changed tag is refused.

`sdlc.py` reaches `RERANK_KEYS` as `retro.RERANK_KEYS`, as `closing.py` already does through
`sdlc.retro`, so the two rules can't drift apart. The comparison is written once in
`_groom_refusals()`: `register_drift()` is a retrospective's whole-register check, and its message
names `/sdlc:idea`, so it isn't called. `entry_problems()` still reads every touched entry. An older
bug that lacks a line `/sdlc:bug` now writes is refused when it is themed, as `--themes` was. The
person drops that row, or fixes the bug with `/sdlc:bug`, and the groom runs again.

**The question (R8).** The edit question is unchanged. The question that records no edit gains
`edit a row`, three answers, so a groom with only unranked seeds can still take a rank. A rank given
there turns it into an edit groom: the table is redrawn and the edit question asked. The preview of
each yes option adds the *Needs a decision* table after what it holds now.

**Removals (R9, R10).**
- In `skills/idea/SKILL.md`: the `--themes` argument, its Step 2 block (with the `status --all`
  run and its rule), its Step 3 table, its Step 4 questions and preview clause, and its Step 5
  line.
- In `scripts/sdlc.py`: `THEMELESS_NUDGE`, `next_up()`'s `themeless` sum and key, and status's
  line. `_next_themes()`'s docstring stops naming "the no-theme nudge's" counts.
- `tests/test_skills.py::test_idea_themes_leave_out_what_status_lists_as_being_built` is deleted:
  what it pinned, leaving out seeds being built, is now `themeless`'s `taken_by` and
  `is_building()` filter, pinned by R2. The nit-retirement test's anchor
  (`**Themes for what has none**`) moves to the next heading.
- Step 0's argument order says that an argument starting with `--` that is neither `--retire` nor
  `--groom` is refused, naming both. This replaces the bare "No idea starts with `--`", which said
  what an unknown flag isn't but not what happens to it.

**Edge cases.**
- No themeless and no unranked seed: the groom is exactly today's.
- A seed both moved and unranked: one row in each table.
- A seed retired in the table: dropped from the *Needs a decision* table and given no theme.
- `--groom` run while `groom_due` says not due: allowed as today, and themes and ranks are offered
  all the same.
- The register on issues: the same edit file, and the groom record written once every write is
  done (`_inbox_issues()`).

## Contracts touched

- **Skills (`tests/test_skills.py`).** `/sdlc:idea` keeps exactly one `WAIT` heading, in
  `SKILL.md`. `groom.md` holds no WAIT, commit or frontmatter and is named in `SKILL.md`. The dialog
  keeps 2–4 answers (three), only a chosen yes approves, and the preview names what each yes writes
  (R8). The description stays over 80 characters and keeps its *Not for*.
- **Narrow `allowed-tools`.** The `status *` rule is removed with its one command (R9), so every
  rule left is used and every command has one. The groom's facts come from `groom`, already
  allowed, never from a filtered `status --json`.
- **The register: `inbox-commit` is the only code that commits it alone.** Unchanged. The groom
  writes through `inbox-commit --from <file> --groomed`, on the base branch in the main checkout,
  through `register_of()`'s backend. `register_file.py` and `register_github.py`, both
  `[review] sensitive`, are not edited: `Set` lines are already theirs.
- **Writes before a WAIT.** None added. `groom` writes nothing (R4), and the edit file is written
  only after the yes.
- **Output checks (`artifact_gaps()`, `entry_problems()`).** Unchanged. Every entry a groom touches
  is still read for its kind's lines, and `priority_problems()` still refuses a `Priority:` on a
  nit or a word outside `high|med|low`.
- **Metrics trailers are a contract: extend, never redefine.** `Sdlc-Groomed: open= updated=
  retired=` is unchanged in shape and meaning. A theme or priority set is an update.
- **Modules loaded by path.** `sdlc.py` reads `retro.RERANK_KEYS` through the `retro` it already
  binds (`_load_retro()`), as `closing.py` reads `sdlc.retro.RERANK_KEYS`. No import is added.
- **Design rule: a change that adds a prescription says why.** This change removes a pass, an
  argument, a nudge and a tool rule, and adds one rule in prose: the groom lists the unranked and
  never ranks. The list itself is a fact the script prints (`unranked`). What can't be a fact or a
  tool is the rule that the model leaves the cell empty. Only the person's word can fill it, and a
  script can't tell who typed a `Priority:` line. That is why the rule is prose.
- **Nothing public names a project.** The spec, tests and docs use neutral entries
  (`reopen-drafts`-style).
- No invariant needs to change.

## Alternatives rejected

- **The groom proposes priorities for the one yes to approve.** Turned down in the discussion and
  the intent. *Ready to build* would come to mean "the model ranked it and the person clicked yes",
  and the line between the two groups is the one place status says a person weighed a seed.
- **Keep `--themes` as an alias of `--groom`.** That would keep a second way in and a name to
  carry forever. A host that types it is refused with the arguments the skill takes, `--groom`
  among them (R9).
- **Drop themes altogether, the subtraction under the addition.** Themes feed status's `Themes:`,
  `status --all`'s one-change groups and `/sdlc-factory:autopilot --themes`. Without them, a new
  entry is tagged only when filed, and the groups go.
- **Count untagged entries in `groom_due()`.** That would be a second reason for *Groom due* beside
  closed changes and moved code. Untagged seeds wait for the next groom instead, and status's
  `Themes:` still shows `(no theme)`. Left to the person (questions).
- **Rank with a plain-text question before the WAIT**, as the grilling's offer works. Every groom
  with an unranked seed would stop the person once more, even when they rank nothing. `edit a row`
  costs a round only when they do.
- **An Explore agent for each unranked seed, to weigh cost and value against the code.** It would
  spend an agent on every *Needs a decision* seed at every groom, unbounded by what moved (O5). The
  evidence is read from the entry, its cited code and the facts, and is `unknown` where they don't
  show it.
- **Have the skill filter `status --json` for the unranked.** That would keep the `status` rule and
  put the split's reading in prose. `groom` prints it from `next_up()` itself.
- **Call `register_drift()` from the groom's guard.** Its message sends the person to
  `/sdlc:idea`, and it checks a whole register. The groom reuses its `RERANK_KEYS` and its notion
  of kept lines instead.
- **Make any `Priority:` line move a seed to *Ready to build*.** Out of this intent. Today only
  `high` does, so a seed ranked `med` or `low` stays under *Needs a decision*, though the groom
  stops listing it (questions).
- **Fold the settings pass (`tune`) into the groom.** Turned down in the discussion: tune is about
  the process's settings, not the register, and seed 2026-12-27-15 covers it.

## Verification

- `./check.sh`: ruff, format check, pytest across the cores, and `claude plugin validate
  --strict`, all green.
- `uv run --group dev pytest -q tests/test_groom.py tests/test_next_up.py tests/test_skills.py`:
  green, with R1–R4, R7, R8, R10 and R12's tests among them.
- `checks.md`'s sections (`## The groom proposes themes`, `## The groom never proposes a
  priority`, `## The themes pass is gone`, `## The docs name the groom for themes`), each exiting
  0, run through ship's acceptance step.
- `uv run --quiet --script scripts/sdlc.py groom` in this repo prints `themeless`, `themes`,
  `unranked` and `open_milestones` beside `seeds`, and `git status` shows nothing new afterwards.
- `uv run --quiet --script scripts/sdlc.py status` prints `Themes:` with its `(no theme)` count and
  no line naming `--themes`.
- `wc -w skills/idea/SKILL.md skills/idea/groom.md`, before and after: together they should hold
  fewer words than before, since the themes pass's prose goes (O7). The plan records both numbers.
- The person's alone (`.sdlc/SDLC.md`, *Checks only a person runs*):
  - `sdlc.py run-cases` on `evals/idea-groom`, a paid run. Its grader's regex still matches both
    question texts.
  - One real `/sdlc:idea --groom` on this repo once the change lands. Its table should propose a
    theme for each untagged idea and bug and list the *Needs a decision* seeds with an empty
    priority cell, and its commit should hold only the lines approved.

