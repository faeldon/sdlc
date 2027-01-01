---
name: retro
description: Run a retrospective, the outermost loop — look across every change and release since the last one, from counts the script gathers, and make five passes (cost, architecture, process, product, direction). The product pass, when the repo has a product doc, scores its outcomes against the evidence the host's commands print. Each finding becomes a .sdlc/work/inbox.md seed, an intent title, or is dropped with a reason. After one approval, rewrite the direction doc (goals, milestones, the next major release) and the product doc's outcome lines, and commit them with the seeds as "Retrospective YYYY-MM-DD", having re-ranked the register's open ideas and bugs (their Priority and Theme lines). Use from the main checkout when /sdlc:status says a retrospective is due (after 2 releases, or a major one), or when the direction is unclear. Not for scans or drift (/sdlc:health), not for cutting a release (/sdlc:release), and never for editing code, skills or the process doc.
argument-hint: "[an area to focus on]"
allowed-tools:
  - AskUserQuestion
  - Read
  - Write
  - Edit
  - Agent
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
disable-model-invocation: true
---

# Retro — look across the loops and set direction

The process has three loops. The **change loop** (intent → spec → plan → build → ship → close)
runs once per change. The **release loop** (release, then publish) runs over a batch of closed
changes. This is the third: it runs over the releases and history since the last retrospective and
asks the slower questions: is the process spending effort where a script would do, is the
architecture still the right shape, are the loops working, is the work moving what its users need,
and where should the next stretch of work go.

**It never edits code, skills or the process doc.** What it finds goes back in as seeds in
`.sdlc/work/inbox.md` and intent titles for `/sdlc:intent`, and comes out the other end as changes.
Besides seeds it writes the direction doc, which says where the repo is headed, and, when there is
one, the outcome lines of the product doc (`docs.product`), never its prose.

**This skill is the expensive look, so it keeps to a budget.** Everything that can be counted
comes from `sdlc.py retro`, as one JSON blob. Don't run `git log` or read closed changes' artifacts:
their titles, problems, tiers, impacts, sizes and dates are in that output. The files to read are
the ones Step 1 names, and no others.

## Step 0 — The counts (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config ; \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit --check
```

Run this from the **main checkout**, on `main`: the record in Step 6 refuses anywhere else. If
`config`'s `work.dir` is inside `.claude/worktrees/`, stop and say so before Step 1.

**With `land` `pr` in the second one's JSON, read `pull-request.md` now**, beside this file, and do
what its Step 0 says before anything is counted: this repo's retrospective lands through a pull
request, and one may already be waiting, which is then all this run does. Without it, this file is
all of it. Then:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro
```

What `retro` gives:

- `since`: the last retrospective (null: the whole history is in range).
- `changes`: each change closed since then, with id, title, tier, impact, the first paragraph
  of its problem, days open, files and lines (over every commit on its branch; null, with a
  problem, when its start can't be found), `release` (the first release tag holding it, null
  while none does: its users haven't had it yet), `serves` (the outcomes its intent named, `none`,
  or null for no line) and `moves` (its `**Moves O1:**` lines: what should change if it works).
- `rework`: each change in the window that fixed an earlier one, as someone declared it: its own
  `reworks:` line, or a bug it fixed whose `Introduced by:` names a change (`via` says which, both
  when both did), whatever the gap in `days`; `dropped` when the earlier change never landed.
  `rework_questions`: lines an earlier change in the window wrote that a later one replaced,
  found by blame with no declared link (`files`, `lines`): questions for this retrospective, an
  undeclared fix or a planned follow-up, never counted as rework.
- `open`, `ideas` (open ideas' count, oldest), `tiers`, `impacts`, and `releases` since `since`.
- `origins`: the window's closed changes by where their findings came from, each list their
  names: `host` (found using what this repo makes in another repo), `self` (found working on this
  one) and `unknown` (no `origin:` line, never read as `self`), with `n` the changes closed.
- `hosts`: in the plugin's own repo alone, the counts from the other repos on this machine its
  gitignored host list names, apart from every other figure; `state` `unmeasured`, with its `why`,
  everywhere else and with no list. `read` (hosts `listed`, `read`, `unreadable` by reason,
  `unlisted`, the installed repos the list doesn't name, `read.at`, the read hosts by where they
  were read, `remote` or `local`, `local_why`, the local reads by why, and the `note`), `window` and `all`
  (closed and dropped, `by_way`, `tiers`, `dropped_at`, `escapes`, `prompts`, `metrics`), `busiest`
  (the host with most closes, its medians by way), `versions` (`setup_recorded`: hosts by the
  version their setup last recorded, never the version they run, so never read as a host
  behind or due an update) and `surface` (the plugin's names the hosts use). Never a host's name or path.
- `harness`: what Claude Code offers, read from the snapshots `sdlc.py harness` left in
  `.sdlc/reports/` (never taken here). `state` `unmeasured`, with its `why`, when there is none;
  else `newest` and `before`, `claude` (`from`, `to`), and `appeared`, `disappeared` and
  `unmeasured` by kind (`cli`, `flags`, `tools`, `commands`, `agents`). In the plugin's own repo,
  `overlaps` (each overlap marker in `docs/FEATURES.md`: `feature`, `built_in`, `state`, `present`,
  and `propose` for an `unevaluated` one present and not yet seeded) and `wraps` (each `wrap`, with
  `present` here and `elsewhere: unmeasured`); `unmeasured` in any other repo.
- `process`: the report's figures, aggregates only. `window` (closed by tier, dropped, and how
  many were `measured`), `cycle` (per tier, median and longest `elapsed`, median `agent` and days
  open), `throughput` (closed per week by tier, by way of building in `ways` and by work class in
  `classes`), `lead` (per tier and way, and per way alone in `ways`), `time` (per tier, the median clocks; over the
  window, their sums and `agent_share`, agent against agent, response and away), `wip` (each
  change's span is its `Close` commit's time less its `elapsed`; how many ran at once, median and
  most), `capacity` (changes by how many ran at once, `1`, `2`, `3+`, each `n` and its medians),
  `rework` (its counts, with `by_approval`, the window's links by the reworked change's approval
  over that class's closed changes, and `by_version`, every declared link within `horizon_days`
  of the reworked change's close by its plugin version, `shown` or `not_yet` as `rate.by_version`
  is) and `escapes`. The four timed views rest on `measured` alone, null with none: never
  read as zero. `report`: the path `retro-commit` writes them to, rendered from
  `templates["retro.md"]`; `sdlc.py retro --report` prints it.
- `by_way`: the factory against the person's own changes, and those whose `Close` records no way
  (`unknown`, never guessed), from `Sdlc-Mode` alone: each way's closed `changes`, `lead` (median
  and 85th percentile), `throughput` (closed per week), `cost` (median tokens for both sides, and
  median dollars where `costs.jsonl` recorded them, each with `missing_because`; a hand-built
  change is missing dollars, never $0) and `escapes` (the escape rate over that way's changes).
  Every figure has its `n`; a small `n` is a hint, not a verdict.
- `scorecard`: the report's pillar table, built from the blocks here. `rows`, each a pillar's
  headline or guardrail figure with its `unit`, `value`, `n`, `last` (the same row in the last
  retrospective's report, null with none), `trend` (`up`, `down`, `flat`, or `unknown` without a
  `last` or under five changes either side) and `note` (why a null value is null, or that it is a
  hint); and `since`. Read a trend the way `rate`'s is read: a small `n` is anecdote.
- `work_mix`, `time_to_users` and `follow_through`: whether the work was aimed right. Each
  change's `work` class (fix, capability, process or debt) and the shares; the median days from
  landing to release, the unreleased apart; and how many of the last retrospective's seeds,
  milestones and proposed intents were done or dropped, against carried or vanished. An intent's
  row is `done` with the `change` whose `proposed:` line names it; a `same_title` on a row names a
  change whose title matches but which doesn't name it, a question for you, never a count. Each has its `n` and what it left
  out (`unmeasured`, `why`, `missing`), null where nothing could be read: never read as zero.
- `experience`: `last`, the last retrospective's rating of how working with the process felt
  (`date`, `rating` 1 to 4 or null, and the person's `line`), null with no earlier one or one
  that asked none.
- `entries`: the register's open ideas and bugs this retrospective may re-rank, each with its
  `priority` and `theme` as they stand. Nits (their `Cost:` and `Value:` rank them) and entries
  being built (their change's) are left out.
- `nits`: the nits ship left open, `[nit]` entries in `.sdlc/work/inbox.md`, by theme, each theme's
  `count` and its oldest's date and `age_days`.
- `bugs`: the `[bug]` entries and their history in the window. `reported`, `fixed` (from each
  `Close` commit's `Sdlc-Fixes:`) and `retired` (from each `Retire` commit's `Sdlc-Retired:`,
  by reason), `triaged` (the issues triage closed without a change, from each `Sdlc-Triaged:`, by
  verdict), `days_to_fix` (median and max), `open` (oldest first), and `escapes`: each change a
  bug was `Introduced by`, with its tier and `way`, the bugs (`escaped`, each with its paths, null when
  nobody recorded them) and `review`, what that change's ship review left: `state` `file` (its
  `findings.md`, each finding marked `names` when the bug's text cites it, by its id beside the
  change's number or slug or by its class whole, or it holds the bug's id, null when the bug's
  text couldn't be read; and `on_paths` when it only shares a file with a bug, which is never
  evidence the review saw it), `trailer` (only the counts) or `unknown`, which is never a clean
  review; each escape's `named` counts its findings that name it. Then `unattributed`, the bugs
  no one tied to a change; on issues, `unknown_details`, the fixed bugs whose details no entry on
  GitHub could fill (`count`, and `why`), which leave the figures that need them lower bounds;
  `rate`, the escapes per closed change in this window by report date
  (split by the introducing change's way in `window.by_way`, and by who approved its landing in
  `window.by_approval`: `person`, `auto`, `autopilot`, `shipped` (no `Sdlc-Landed`) and
  `unrecorded`, each apart, never folded together; with `older`, those from changes
  closed before the window, and `unplaced`, those from no closed change) and the one before, and
  its `trend` (`up`, `down`, `flat`, or `unknown` when either window is too small to say);
  `rate.by_close`, the same bugs by the window their introducing change closed in, this one's and
  the one before; and `rate.by_version`, by plugin version at close over `horizon_days` past each
  change's close, `shown` only once a version's newest change is that old, else `not_yet` with
  the day it will be; and
  `important`, the window's Important findings with their class, beside `important_unknown`,
  the changes with no `findings.md` to read, or one that no longer parses: its review's
  `problems` say which sections.
- `unmeasured`: signals history doesn't record.
- `simplicity.workarounds`: where the process got in the person's way. `outside` and
  `hand_record` list the commits on the base branch no change or command made (a record's apart),
  `restored` the register entries filed again after they left, `unknown` the commits before a
  change whose start couldn't be found, and `overrides` the factory's ejections by cause, its
  stopped trains and the fixes asked at landing. Each count carries its `n`, null over none.
- `simplicity.subtraction`: what could go. `repeats` lists each path 3 or more closed changes
  touched within 7 days (tests, records and hotspots left out), `chains` each run of two or more
  declared `reworks:` links, and `rules` the review bullets, host rules and required fields at
  each end of the window, with each one added and removed by name. Which rule caused a stop is in
  `unmeasured`, never counted.
- Trust: `process.lead`, `process.escapes`, `metrics` and `spend` each carry `coverage`
  (`measured` of `of` changes) and `missing_because`. Read a `greyed` one, under half its
  changes, as a hint, never a finding. Before reading any trend, rule out
  `process.underneath.changed`: a Claude Code, model or plugin version that moved can shift every
  figure at once.
- `prose`: each skill's size and estimated tokens (its `SKILL.md`, which every run reads; the files
  read only when a branch applies are its `branches`) and commands, plus the host docs the skills
  read; where the factory is in play, `factory_skills` sizes its skills the same way.
- `architecture`: where the code is going, from git. Each change in `changes` carries `added`,
  `deleted` and `by_kind` (`code`, `tests`, `docs`, told apart as `kinds` says: the conventions,
  or the host's `retro.test_paths` and `retro.doc_paths`), and `size` gives each tier's medians
  over the window. `hotspots` (the files the most changes touched, ranked apart under `code`,
  `tests` and `docs`; `lines` null with `gone` false is a binary or empty file, with `gone` true
  a deleted one) and `co_change` (pairs three or more changes touched together, under the kind
  both files share or `mixed`) read the last 30 closed changes, past `since` (`lookback`).
  `largest` gives the biggest files and `totals` each kind's files and lines, both now and at the
  last retrospective (`then`, `growth`; null on a first one). `host` is a row per
  `retro.indicators` command, as `evidence` is: what it means is the host's. Output printed as
  JSON rows is read into `rows`, each with its `name`, `unit`, `value`, `last` (the same row in
  the last retrospective's report, null where it had none) and `change`, and `output` is then
  null; any other output stays in `output`, with `rows` null and `not_rows` saying why.
- `spend`: what each change spent beside its size. `tiers` gives per tier the median comment
  share, agent `out` tokens per added code line and tool calls per added code line (null under
  three changes); `outliers` names each change over twice its tier's median, with the `measure`
  and how many `times`; `tools` lists the names `most_called` and with `most_errors`, each with
  its `error_share` and `changes`. `recorded` changes carry tool calls and words; `unrecorded`
  ones (`why` says why) are in no call or word figure, never zero.
- `tests`: what Step 7's survey line reads. `times` comes from the host's `retro.test_times`
  commands, each printing a JUnit XML report: its `state` is `unset` (no command), `failed`
  (no command gave a test case; each row in `commands` says why) or `ok`, with the counts
  (`tests`, `skipped`, `untimed`), the total `seconds`, the `median`, the ten `slowest` (each with
  its `share` of the total), `slow`, those at least ten times the median and a second, and
  `files`, the ten files by seconds, each with its `cases`, `seconds` and `share`.
  `drifted` names each test whose code moved without it over the same 30 changes as
  `architecture`: the change that last touched it (`last_change`), the `code` files beside it
  there that it loads and that changed since, and in how many `later` changes; a golden or
  fixture loads nothing and never drifts; null with no base branch. `due` is
  true when any test is `slow` or `drifted`. `failures` gives, for each of `slowest` and each
  guard test `retro.guards` names, in how many recorded gates it `failed` and its `last` (the
  change, its close day, the `claude` and `models` it ran on), a guard no case matches `unmatched`,
  with `coverage` and `note`, which says these figures undercount; its `state` is `unset`, `none`
  (no gate attempt recorded) or `ok`. Cite a figure with the note's caveat, and never call a test
  with no recorded failure useless.
- `questions`: each saved question answered on this repo's change records, the plugin's and the
  repo's own `.sdlc/questions/*.sql`, in name order: its `name`, `asks` (what it answers),
  `source` (`plugin` or `repo`), `state` (`ok`, `failed`, `timed_out` or `off`), its `columns`,
  up to 20 `rows` and `more` left out, and `why` it has no answer; the report shows them under
  `## Questions`.
- `direction`: the current direction doc's goals, milestones and proposed intents by id (`items`, each `open`,
  `done`, `dropped` or `revised`, with `serves`: the outcomes a goal's line ends with, `(O1, O3)`,
  or the goals and outcomes a milestone's `Serves:` line names), its format `problems`, the `next_ids` to give new ones (`G`, `M` and `I`), and
  `milestones`: for each open milestone, what every seed and change on its `Groups:` line became
  (a change `closed`, `open` or `unknown`; a seed `shipped` by a change, still `open`, `dropped`
  when an `inbox-commit` `Retire` took it out of the register, or `vanished` with none of these). Empty items with no doc, or a doc without ids, means a
  first retrospective.
- `metrics`: what `/sdlc:close` measured on each change in range and wrote on its `Close` commit,
  as medians per tier and way of running (`manual` or `factory`):
  - the four clocks: elapsed (calendar time, never effort), agent, response, and away, with
    blocked apart;
  - stops against the gates `required` and the host's `target`;
  - `prompts`, the tool prompts the person answered, across the window: each by name
    (`Bash:git:push`, `Edit`) with `asked`, `rejected` and the `changes` it came from, the
    permission `modes` the changes ran in, and how many changes `recorded` them (a `Close` commit
    from before has none, never zero);
  - `extra`, the stops beyond approvals and questions, across the window, by kind: `after_gate`
    (typed once the WAIT was answered), `revise` (before it), `asked` (answering a question the
    agent put in prose), `interrupt`, `fix` (asking for the review's own findings to be fixed,
    before the WAIT) and `unprompted`, each with the `changes` it came from; the
    `harness` entries and other slash commands (`command`) left out of the stops; and how many
    changes `recorded` them (a `Close` commit from before counted those as stops, unclassified);
  - tokens per stage and per sub-agent role;
  - ship's findings: by rank (`preexisting` apart), by pass, and their `dispositions` by pass,
    summed only over the `answered` changes, whose trailers carry them;
  - `in_change`: rework within each change, not the follow-up `rework` above. The first-time
    rate per stage (`first_time`) and for whole changes (`all_first`), the median of each rework
    count, and what spikes cost, kept apart from rework.

  `uncaptured` counts changes close couldn't measure. They're not guessed at.
  Read stops as upper bounds: a harness message that arrives as a plain user entry looks typed,
  so it can count as an `extra` stop.
- `product`: null with no product doc. Otherwise its outcomes by id (`items`, `problems`,
  `next_ids`), and `outcomes`: for each open one, the changes closed since `since` that serve it
  (with `release` and `moves`) and the open changes that do. `unlinked` are closed changes with no
  `serves:` line, `none` the ones that serve no outcome on purpose, `unserved` the open outcomes
  nothing serves, and `stale` the open changes naming an outcome already struck. `uncited` are the
  open goals and milestones whose `serves` reach no open outcome (a milestone through its goals
  too), each with what it `reaches` and `why`: `none` (it reaches no outcome), `closed` (only
  struck ones) or `unknown` (it names an id neither doc holds). `none_themes` groups the `none`
  changes by their seeds' `Theme:` (`theme`, `changes`), `recurring` at three or more; `(no
  theme)` never recurs. `evidence` is a
  row per `retro.evidence` command: its `output` (capped, `truncated` when cut), `exit` and
  `error`. What it means is the host's: the script passes it through unread.

`problems` names any change whose intent couldn't be read: report it, don't guess around it.

## Step 1 — Read what sets the lens

`config` says where each is. Read them once:

- **The process doc** (`docs.process`), read after the plugin's guide (`docs.process.guide`, when
  `config` gives one), its blocks standing in for the guide's of the same heading or lead: the
  stages, tiers and "Signals worth watching". This is what "working" means here.
- **The policy doc** (`docs.policy`): the invariants. An architecture finding that needs one moved
  says so.
- **The direction doc** (`docs.direction`), if it exists: what the last retrospective set. The
  first thing this one says is how the repo did against it.
- **The product doc** (`docs.product`), if it exists: who the users are, the problem, the outcomes
  and how each is measured, and the bets, and the Horizon: the long-term ideas the person sees
  coming, which nothing counts. This is what "the right work" means here.
- **The context docs** (`docs.context`): what a session is told about the repo.
- **The open entries**, printed below, so a finding already a seed is dropped as a duplicate.
- **Three skills at most**: the three largest by `est_tokens` in `prose.skills` (or by `tokens` sum
  when measured), plus any the argument names. They sit next to this one, in the plugin's
  `skills/` folder.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries
```

## Step 2 — Five passes

Each finding is one line: what it is, the evidence from Step 0 or 1, and its disposition (Step 3).

1. **Cost.** Steps a skill does in prose that are deterministic: they read the same inputs and
   reach the same answer every run. Each finding names the skill, the step, what the step decides
   mechanically, the `sdlc.py` command that could do it instead, and its tokens (estimated from
   `prose`, or measured from `tokens`). Also docs every run reads in full when it only needs one
   section.
2. **Architecture.** Structural problems the counts or the docs point at: one file or function
   doing several jobs, a boundary missing (something wired in where it should be behind an
   interface), the same logic in two places. Name the files and say what shape would fix it.
   Each finding cites the `architecture` number behind it: a hotspot, a `co_change` pair, a
   file's `growth`, a kind's `totals` against `then`, a `host` row. A `mixed` pair, a code file
   and its own test or doc, is expected, not coupling. A finding with no number behind it says it
   rests on reading alone. A lock or generated file in `largest` is named and passed over. A file
   at the top of `hotspots.code` is one most changes had to touch: say whether that is a boundary
   missing.
3. **Process.** The process doc's signals, computed: change age, `rework` (each link with what it
   fixed), the tier mix (tier drift: is everything becoming Tier 2?),
   impacts per release. Ask about each of `rework_questions` that holds more than a line or two:
   whether the later change fixed the earlier one, and if so, that its `reworks:` line was missed.
   Say what each one says. Also
   each `unmeasured` signal, and whether it's worth a seed to measure it. From `metrics`:
   - where a change's time goes (agent against the human's response, away and blocked);
   - how far stops are above `required` and `target`;
   - which prompts recur across changes (`prompts`), against the modes they ran in: a prompt a
     skill's rules should have covered is a seed naming the skill and the rule; in `auto` the
     classifier decides and asks no one, so few prompts there says nothing about the rules;
   - which kinds of extra stop recur (`extra`): an `after_gate` or `asked` kind recurring across
     changes is a skill that could ask it in its WAIT instead, and a seed naming the skill;
     `revise` and `unprompted` are the person's own conversation, worth naming, not cutting;
     `fix` is the review working, not a cost to cut;
   - which stage or role the tokens pile up in;
   - from `spend`, each outlier: a change that commented, talked or called tools far more than
     its tier's size needed. Say which measure and by how much, and whether its size explains it.
     A tool high in `most_errors` with a high `error_share` across changes is spent calls: a
     seed naming what keeps failing. Read it beside `recorded`: a few changes are anecdote;
   - from `in_change`, which stage most often misses first time and which rework count drives it
     (a spec edited after design is a Stage 2 problem; failed gate runs a build one), and whether
     spikes are buying fewer misses later;
   - the review's noise: per pass, the findings answered `wrong` against all its answered ones,
     and `intentional` and `minor` beside them. A pass that is mostly noise is a finding for the
     review doc. Read it only beside `answered`: a few changes are anecdote, and a trailer from
     before dispositions is unknown there, never a clean review.

   Cite `process` for time and load: cycle time per tier, `agent_share`, and `capacity` (whether
   changes that ran alongside others took longer), each with the `n` behind it, so a finding names
   a figure the committed report holds. Say how many changes the numbers rest on, and that
   `uncaptured` ones aren't in them.

   Then `simplicity.workarounds`: where the process got in the way. An `outside` or `restored`
   row that recurs across the window, or one that stands out on its own, is a finding whose
   disposition is a seed naming what the process lacked (the command or skill the person went
   round, or the register step that lost the entry), citing the commits. A `hand_record` row is a
   question first: which record needed fixing by hand, and why no command fixed it. Read each
   count beside its `n`, and `unknown` as not counted, never outside.

   Then `simplicity.subtraction`: what could go instead of what keeps being added. Each `repeats`
   row or `chains` run is a finding whose disposition is a seed titled `Rethink <path or chain>`,
   citing the changes. Each `rules` kind whose `added` outnumbers its `removed` is a finding that
   names each added item and asks whether it earns its stops, read beside `metrics`' stops and
   `extra`, never as proof that it caused them. An item the figures show nobody needed is proposed
   for removal as a seed.

   Then the debt in `nits`: each theme's count and oldest age against the threshold the process
   doc's section on nits sets. A theme past it is a finding whose disposition is one seed to pay
   that theme down in a single change, never a seed per nit. The `[nit]` entries themselves are
   ship's to edit, never this skill's.

   Then `bugs`: what got through. Weigh each escape against the introducing change's tier: a
   Tier 1 that let a high-severity bug through says the tier rule let something risky skip its
   spec. Then say which layer should have caught it, from its `review`:
   - **no finding that `names` it**: the passes missed it, a class the review doesn't look for;
   - **a finding that `names` it answered `wrong`, `minor`, `intentional` or `recorded`**: the
     review saw it and let it through, a finding about how that answer was reached;
   - **`unknown`**, or `names` null: say so; it is never evidence the review was clean.

   A finding `on_paths` alone only shares a file with the bug: never read it as the review
   having seen the bug.

   A missed class, or a class two or more changes' `important` findings share, is a finding whose
   disposition is a seed holding the exact `- **lead**` bullet for the review doc's "The ways this
   repo's code fails" (or the lint rule or test that would catch it instead), citing the bug ids,
   the change and the findings it rests on. Say how many are `unattributed`, since an escape no
   one tied to a change counts toward neither.

   Then `rate`. On `up`, propose tightening the review as a seed: the exact path for `[review]
   sensitive` in `.sdlc/config.toml`, the fresh review on every change, or a class made blocking,
   whichever the escapes point to. On `down` or `flat` with `review.sensitive` or
   `review.irreversible` set in `config`, a loosening may be one, with the same evidence. On
   `unknown`, say why and propose nothing about the review's depth. Each such seed states both
   rates and how many changes they rest on: a few changes are anecdote.

   A bug open long, or `days_to_fix` growing, is a finding whose disposition is the intent that
   fixes it. Bugs themselves are `/sdlc:bug`'s to file and retire, never this skill's.

   Last, the settings: a figure these counts already hold that argues against a setting's value
   in `.sdlc/config.toml` (`pipeline`'s gate seconds and slot waits against `commands.check`, its
   round checks a landing put back against `commands.round_check`, its landings by how they were
   gated against `commands.land_rest`, `metrics`' stops far past `target` against
   `metrics.stop_allowance`) is a finding naming the key, its value and the figure, whose
   disposition is tune: `/sdlc:setup tune`, never a seed and never a proposed value, since tune's
   own question decides. `[review]`'s depth stays with `rate`, above, as a seed. Read no tune
   output for it, and a small `n` argues against nothing. The same holds for a value in
   `.sdlc/factory.toml`, only where `prose.factory_skills` is present (`pipeline`'s slot waits
   against `machine.slots`, its base moves against `land.moves`, its ejections against
   `land.batch`, its share of runs at full depth against `rounds` and `[light]`), its disposition
   tune: `/sdlc-factory:tune`. Run neither tune: each edits its own file behind its own question.
4. **Product**, only when `product` isn't null. Whether the work is going where the users are,
   judged from `product.evidence` against each outcome's measure in the product doc. Score every
   open outcome in `product.items` the way the direction pass scores its items (done, dropped,
   revised, carried), citing the evidence row that decides it, or saying none bears on it: an
   outcome with no evidence is carried, never done. For each change in `product.outcomes`, say
   whether what its `moves` said should change did, and note a `release` of null: its users
   haven't had it, so no evidence can show it yet. Then name the `unserved` outcomes, the `stale`
   changes, anything the evidence shows users need that no outcome or seed covers, and the bets
   the evidence breaks. A share of `none` and `unlinked` that keeps growing is a finding too.
   Name each `uncited` goal and milestone with its `why`, as `G7 (…): none`. For each
   `recurring` theme in `none_themes`, either propose a new outcome line covering that work,
   `- O<n>. **<name>.** …` numbered from `product.next_ids`, or give the reason it isn't an aim
   under *Dropped findings*. Name a `(no theme)` group by its count alone.
   Name every outcome by its id and its `name` from `product.items`, as `O1 (Unaided setup)`:
   an id alone means nothing to someone without the doc open. With no product doc, skip this pass
   and say so in Step 7.
5. **Direction.** First, close the loop: score every `open` item in `direction.items`, for *Since
   the last retrospective*, as one of:
   - **done**: struck `~~…~~ Done: <evidence>`, citing the change or release (a milestone whose
     `milestones` rows are all `closed`, `shipped` or `dropped`, at least one built, is the usual
     case);
   - **dropped**: struck `~~…~~ Dropped: <reason>` (a milestone whose `milestones` rows were all
     `dropped`, its seeds retired, is the usual case);
   - **revised**: struck `~~…~~ Revised → <new id>: <reason>`, with the new item written beside it;
   - **carried**: left open, saying what's left. Partial progress is carried, never "partly done".

   A `vanished` seed is worth saying out loud: it left `inbox.md` with no change behind it and
   no `Retire` (a `dropped` one was retired on purpose). Weigh `experience` (its `last`) beside the
   figures: a low rating, or its line, is a hint from one person about where the process got in
   the way, worth checking against the figures, never a finding on its own.

   Read `origins.host` as evidence from use in another repo: set it against each goal, milestone
   or bet the direction and product docs say waits on such evidence, citing how many changes came
   from a host, of `n`, with `unknown` beside it, since a change with no line could be either.
   When every change in the window is `unknown`, say nothing about origins.

   Read `hosts` the same way, as evidence from other repos: with `state` `read`, a goal or
   milestone that waits on another repo's use (a pilot of the factory, say) is judged from
   `hosts.all.by_way.factory`, with `hosts.read.read` as its `n` and the note that it is one
   machine's sample; "no host change was factory-built (n 3 hosts)" is shown, not asserted. Set
   `hosts.busiest` beside this repo's `by_way` where the cost of building by hand is in question.
   In your own words, and never naming a host: no figure here names one, and nothing you write may.
   With `state` `unmeasured`, say nothing about hosts.

   Read `harness` for what Claude Code added or took away, beside `process.underneath`. File each
   `harness.overlaps` row's `propose` as one seed, titled as `propose` says, whose body carries
   the line `Evaluates: <built_in> against <feature>`: an evaluation (`guide/process.md`, *What
   Claude Code adds*), never a swap. Show each `harness.wraps` row with its `present`, a wrap to
   revisit; never propose an adopt from it, since `elsewhere` is unmeasured.

   Then,
   given the above and the product pass first of all, propose up to three open goals and the milestones that reach them, new ones
   numbered from `next_ids`. Each goal ends with the outcomes it answers to, `(O1, O3)`. Each
   milestone says what is true when it's done and has one `Groups:` line naming its changes and
   seeds, each seed by its id, and one `Serves:` line naming its goal or outcomes, an outcome the
   product pass proposed included. A Horizon idea in the product doc that the evidence or a new
   goal makes due gets a seed or a milestone for its first buildable piece, never the idea whole,
   and the idea stays where it is. Then say what would make the next **major** release: the
   new direction, or the body of capability that changes how the product is used (the process doc,
   Releases), and the milestones it waits on, or that none is planned. A person decides one; the
   changes' impacts never add up to it.

   Last, **re-rank the register** for that direction, from `entries`, so status's Next up starts
   the next cycle in the order this retrospective decided. Propose only the lines that change,
   each with one reason:
   - `Priority: high` for what the new goals and milestones make urgent, or what a pass found
     biting now (stops past their target, a rule a seed says is broken, landed work unpushed);
   - `Priority: low` for what the direction puts off;
   - removing a `Priority:` line that no longer holds;
   - a `Theme:` for an entry without one, reusing a theme already in use when one fits.

   Never a nit or an entry being built: `entries` leaves both out. A seed you judge no longer
   wanted is not re-ranked: name it as a retire candidate, for the person to retire with
   `/sdlc:idea <id>`. A retrospective never removes or rewrites an entry, and `retro-commit`
   refuses one that does.

## Step 3 — Give each finding a disposition

Every finding ends in exactly one of these, or it doesn't go in the report:

- **Seed**: a `.sdlc/work/inbox.md` entry, `## [<id>] [idea] Title`, with a short paragraph: the
  problem, the evidence, and "Raised by the retrospective of YYYY-MM-DD." A finding that comes in
  phases is one seed per phase, each later one with an `After: <earlier seed's id>` line, so
  `/sdlc:status` puts forward only the phase that's next. A change to the review doc or to
  `[review]` is a seed too, its body holding the exact text proposed (the bullet, the path), so
  the change that makes it gets ship's review.
- **Intent**: a proposed title for `/sdlc:intent`, for one that needs a decision now, written as a
  `- I<n>. <title>` line under the direction doc's `## Proposed intents`, so the next
  retrospective's follow-through scores it. Don't open it: that skill has its own approval.
- **Dropped**: with its reason, which goes under the direction doc's *Dropped findings*.
- **Tune**: a setting the figures argue against (Step 2's process pass), shown with the key, its
  value and the figure, and named in Step 7's end line for its tune to propose a value behind its
  own question: `/sdlc:setup tune` for a `.sdlc/config.toml` key, `/sdlc-factory:tune` for a
  `.sdlc/factory.toml` key. It writes nothing here.

A finding that duplicates an open change (in `open`) or an existing seed is dropped, naming which.

**Then the insights, in `insights.md`:** cut each synthesis question's figures with
`retro --insights`, answer every question with its own `sdlc:insight` agent at once, and fold
each answer's Disposition in here, beside the passes' findings.

## Step 4 — Draft and show it

Draft the whole direction doc from `templates["direction.md"]` in `config`, every section filled
and no `<` prompt line left, and every new seed exactly as it will be appended, with its id. Take
the ids for all of them in one call, `<N>` being how many:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry --count <N>
```

Every id the current doc has open is still there, open or struck with its status; one already
struck may be left out. That holds for its proposed intents too: carry every open `I` id, and
strike each one follow-through scored `done` with `Done: <change>`, the change its row names
(`- ~~I4. …~~ Done: 052`). Number each new intent title from `direction.next_ids.I`, and
write the `## Proposed intents` section after *Milestones* even when the template has no
`## Proposed intents` heading (a host's own override may lack it); with no titles, it says "None
proposed". With a product doc, draft its outcome lines the same way: each open one carried or
struck with its status, new ones numbered from `product.next_ids` with a short bold name
(`- O5. **<name>.** …`), and every other line of it
left exactly as it is. A change to its users, problem, measures, bets or Horizon is the
human's: propose it as an intent title. Show each doc's changes, followed by the intent titles, each with its id
(`I4. <title>`), and list the status
changes first: they are the decisions this approval makes. Then the re-rank, as a table of the
lines that change (id, title, priority and theme from → to, the reason), and the retire
candidates, which this approval doesn't touch. Then every insight from `insights.md`, as the
report will show it: its title and headline, the question, and its Evidence, Recommendation and
Disposition, a `seed` with the id it takes; and any `problems` `retro --insights` gave.

## Step 5 — WAIT for explicit approval

Ask literally:

> `Write <docs.direction> with these <K> status changes (done, dropped, revised), append these <N> seeds to .sdlc/work/inbox.md, then commit both as "Retrospective <today>"? (yes / revise / no)`

When the product doc's outcome lines change too, name it: `Write <docs.direction> and the
outcomes in <docs.product> with these <K> status changes…, then commit all three as…`. When the
re-rank changes any line, add it after the seeds: `…append these <N> seeds to .sdlc/work/inbox.md,
set these <M> priority and theme lines in .sdlc/work/inbox.md, then commit…`; with none, leave it
out. When there are new intent titles, add `, record these <P> intent titles` after the seeds
(or the re-rank), `<P>` being how many; with none, leave it out. Before `then commit`, always add `, with the report at <report>,` (`report` from Step 0): the
commit holds it too. With the insights answered, that is `, with the report at <report> and its <Q>
insights,`, `<Q>` being how many: the report holds them. With `land` `pr`, the script's `commits`
takes the place of the commit's own clause, word for word (`pull-request.md`, Step 5).

Then the rating, literally:

> `How did working with the process feel since the last retrospective? Pick one, or type its number and a line in Other (4 smooth / 3 fine / 2 rough / 1 in the way)`

Ask it with `AskUserQuestion`: both questions in one `AskUserQuestion` call, the approval first and
the rating second, each the text before its parentheses as the question, each answer in them an
option in that order, labelled as written, `header` the skill's name, and the status changes, then
each new seed's heading line, then each new intent title's `- I<n>.` line, as the `preview` of each yes option, which is the approval's `yes`
alone. The rating has no preview. A preview past 40 lines keeps its approving part and ends
"… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a
chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
refused is a no. The rating never approves, and never decides the approval: a yes with the rating
dismissed, empty or refused still approves, and a dismissed or empty rating is no rating, never a
default. On `revise` or `no` the rating is discarded, and asked again with the next draft. If the
tool is unavailable or refused, ask the same text, the approval first, answers in parentheses, right
after what the preview holds, and stop; a rating typed after the yes is the rating's answer.

**Write nothing until the human says yes.** Approval is for this draft only: after a revision, show
it again and ask again.

## Step 6 — Write and record it

`Write` the direction doc at the `docs.direction` path, and `Edit` the product doc's outcome lines
as approved. `Write` the re-rank and the seeds to `<today>.md` in the folder `config`'s `work.edits`
names: a `Set <id> Priority:` or `Set <id> Theme:` line for each approved one, with its new value or
none to remove it, then a blank line and each seed, as shown. With neither, write no file and leave
`--from` out below. Then `Write` the approved insights to `.sdlc/retros/<today>.insights.md`, one
block per question, its title as the heading and each field on its own line, every `seed` with its
id:

```
## Speed

Headline: …
Evidence: …
Recommendation: …
Disposition: seed <id>
```

When the rating question got an answer, `Write` it to `.sdlc/retros/<today>.experience.md` as
one line, `Answer: <the answer>`, verbatim, exactly as chosen or typed: never parse or reword it.
With no answer, write no file. Then:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit --from <file>
```

With `land` `pr`, run it as `pull-request.md`'s Step 6 says instead. It writes the report at
`report` itself, from history and the insights draft, and commits it with exactly those files as
`Retrospective <today>`: never write or edit the report by hand. The draft is rendered into the
report's `## Insights` and removed once the commit is made, never committed;
with no draft, the section says the insights weren't answered. The experience draft is read the
same way into `## Experience`, the script reading the rating and the line out of it; with none,
the section says no rating was given. It refuses (writing nothing) when
anything else in the tree is changed, when it isn't the main checkout on `main`, when today
already has one or the report is already there, when the draft misses a question, a field or a
known Disposition, or names a seed the register lacks, or when the experience draft has no
`Answer:` line, or when a new doc drops a goal, milestone or outcome the committed one left open,
or breaks the id format, or when a register entry was removed or changed beyond its `Priority:`
and `Theme:` lines. A refusal naming an id means the draft lost it: put it back, carried or
struck with its status (or the entry as it was), show the change and ask again. That commit is the
next retrospective's boundary.

## Step 7 — Report and stop

With `land` `pr`, start with what `pull-request.md`'s Step 7 says: nothing is on `main` yet.
Give the commit, the direction doc's path, the report's path, the status changes, the seeds added, the priority and
theme lines set, whether a rating was recorded (and the rating, or that none was given), and the
proposed intent titles, each with its id and `run /sdlc:intent I<n> to open it`. Name each
retire candidate with `/sdlc:idea <id>`, for the person to retire, or not, one at a time. With no product doc, end with: `No product doc,
so no product pass: run /sdlc:setup product to add one.` When `tests.due`, end with: `Tests are
due a look: run /sdlc:survey to read the costliest tests and the code they pay for.` When
`tests.times.state` isn't `ok`, end with: `No test times, so /sdlc:survey ranks no test by cost:
set retro.test_times to time them.` When `hosts.read.unlisted` is above 0, end with: `<n> installed repo(s) not
in your host list: run sdlc.py hosts in a terminal to see them and add or exclude each.` When
`hosts.read.at.local` is above 0, end with: `<n> host repo(s) read at their local base: run sdlc.py hosts --fetch in a terminal before the next retrospective to read them at their remote's.` When
`harness.state` is `unmeasured`, end with: `No Claude Code snapshot: run sdlc.py harness in a
terminal (free), or sdlc.py harness --probe (one paid call) to record its built-ins too.` When
the process pass found a setting the figures argue against, end with: `<n> setting(s) the figures
argue against: run <tunes> to see their figures and propose values.`, `<tunes>` naming
`/sdlc:setup tune` for a `.sdlc/config.toml` key, `/sdlc-factory:tune` for a `.sdlc/factory.toml`
key, or both, joined by `and`, by the files the findings' keys live in; with none, leave it out.
Then stop.

## Out of scope

- Editing code, skills, the process doc, the policy doc, the review doc or `.sdlc/config.toml`:
  that's a change, through `/sdlc:intent`.
- Editing the product doc's users, problem, measures, bets or Horizon: only its outcome lines.
- Quoting evidence output into the direction doc, the product doc or `.sdlc/work/inbox.md`: findings
  are written in this skill's own words, and a line of evidence goes in only when the human
  approves that line at the WAIT. Evidence can hold what a host's users did. The same holds for
  `hosts`: its figures are cited in this skill's words, never a host named.
- Editing or deleting a test: `/sdlc:survey` reads the tests, and pruning is a later change.
- Opening intents, cutting releases, and pushing: the script alone pushes, and only a proposed
  retrospective's own branch.
