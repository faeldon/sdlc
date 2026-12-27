---
id: 616
slug: factory-tunes-its-settings
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 616 — The factory tunes its own settings from what its runs show · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. `factory.py tune`, run from any checkout, reads the main checkout (`main_checkout()`) and prints one JSON object with the parts `window`, `keys`, `overall`, `max_runs` and `warnings`, a key or an `overall` row a line, as `sdlc.py tune`'s `cmd_tune()` prints. It writes nothing: no file in the checkout or in the git common dir, and no ref. `test_tune_prints_a_key_a_line_and_writes_nothing` in `tests/test_factory_tune.py` fails if `git status --porcelain`, the git common dir's listing or `git for-each-ref` differs after the run.

R2. `keys` holds every key `.sdlc/factory.toml` takes, once each, in a fixed order: the top-level keys of `DEFAULTS` and the keys of its tables, dotted (`light.rounds`, `land.probe`, `park.deadline`, `ui.serve` …); `models.<role>` for each of `ROLES`; `effort.<key>` for each of `EFFORT_KEYS`; and `autopilot.<key>` for each of `autopilot.CONFIG`, with `autopilot.debt_weights.<k>` and `autopilot.risk_weights.<k>` for `DEBT_WEIGHTS` and `RISK_WEIGHTS`. No `REMOVED_KEYS` key is listed. Each entry has `key`, `value` (what `load_config()` resolves now), `default`, `set` (whether the main checkout's `.sdlc/factory.toml` sets it) and `guards_review`, plus `figures` (a list, possibly empty) and `note` when one holds (R12). A `models.<role>` default is the model `model_for()` gives with no `[models]` entry. `test_tune_lists_every_key_once` builds the expected list from those constants, so a key added to any of them and missing from `tune` fails it, and so does a key listed twice.

R3. `guards_review` is true exactly for the keys in `LIGHTENS_REVIEW` (Design, *Which keys can lighten a review*): `reviewers`, `rounds`, `light.reviewers`, `light.rounds`, every `models.*` and `effort.*`, `patch.review_lines`, `land.auto`, `land.behind`, `land.probe`, `ui.serve`, `ui.paths`, `ui.shoot`, `ui.pages`, `ui.widths`, `autopilot.enabled`, `autopilot.guards`, `autopilot.debt`, `autopilot.risk`, and every `autopilot.debt_weights.*` and `autopilot.risk_weights.*`. `test_tune_marks_the_keys_that_can_lighten_a_review` pins the list, and fails if a key leaves the set or another joins it.

R4. Every figure is a row `{"figure", "value", "n", "of"}`, or, with nothing to take it over, `{"figure", "value": null, "n": 0, "unmeasured": <why>}`. A figure is never 0 for nothing. A row whose `n` is below `TUNE_FEW` (5) also carries `"few": true`. `test_a_figure_is_unmeasured_never_zero` and `test_a_figure_over_too_few_changes_says_few` fail on a 0 with no records, and on a row over 4 changes without `few`.

R5. The figures are taken over the newest 30 changes (`TUNE_WINDOW`) with a `Close` commit on the base branch's first-parent line, found by the existing `closes()` walk. Each change's records are read at its own commit (`closes()`'s `commit`) through `show`/`listing` callables, by `run_records`' readers alone. `window` gives `changes`, `of` (30), `factory` (changes with a `decision.md`), `by_hand`, `first` and `last`. A change built by hand counts in `window` and in no figure. `test_tune_reads_the_newest_thirty_closes` (a fixture with 31 closes, the oldest carrying records that would change every figure) fails if the 31st is read, or if a by-hand change adds to any `n`.

R6. `reviewers` and `light.reviewers` each carry, for every reviewer role the window's runs used, the `- CHANGE:` lines it asked for, those the arbiter dropped and the kept share (`run_records.run_counts()`' `reviews`). `n` counts the factory changes that role reviewed in. A run from before the arbiter leaves `dropped` unknown, and the share is taken only over runs that recorded it, never with those counted as 0. `light.reviewers` also carries how often the builder's panel skipped each reviewer (`pipeline_counts()`' `skipped`). `reviewers` carries one fixed unmeasured row, the escapes each reviewer let through, whose why names `/sdlc-factory:eval`. `test_tune_counts_each_reviewer_s_kept_and_dropped_lines` fails on a role mixed with another, or on a pre-arbiter run counted as nothing dropped.

R7. `rounds` and `light.rounds` each carry their depth's review rounds per change, median and p85, from `run_counts()`' `rounds`, split by `pipeline_counts()`' `depth`. Each also carries how many changes reached the key's value as set now, and the approver's READY and ESCALATE decisions. A change with no recorded depth counts in neither. `test_tune_splits_rounds_by_depth` fails if a light run's rounds reach `rounds` or a full run's reach `light.rounds`.

R8. `models.<role>` carries the role's spend per change (dollars and agent minutes, median and p85), split by model. `effort.<role>`, for each of `ROLES`, carries the same split by effort. Both come from `run_records.spend_rows()`, whose rows gain an `effort` field: the `effort` string from the `runs/costs.jsonl` row, or null without one. The four case keys (`sensitive-builder`, `fable`, `autopilot-planner`, `intent-writer`) carry no figures. `test_spend_rows_carry_their_effort` in the run-records tests fails without the field; `test_tune_splits_a_role_s_spend_by_model_and_effort` fails on a role's rows counted under another role, or under a model or effort they didn't run on.

R9. `machine.slots` carries the window's waits for the machine per change, by cause (`run_records.machine_waits()`), and, by step, the cores used against the share given (`run_records.use_by_step()`). `test_tune_reads_the_machine_waits_and_use` fails on a change with no rows counted as a wait of 0, or on two steps summed into one.

R10. `land.batch` carries the window's train sizes (`pipeline_counts()`' `train_size`) and ejections by cause. `land.moves` carries base moves per landed change (`moves`). Each `n` counts only landed factory changes. `test_tune_reads_the_landing_figures` fails on a change that never landed counted in either.

R11. `overall` holds the red round gates per build (`pipeline_counts()`' `builds`), mends by cause and by role (`run_records.autonomy_counts()`), and spend per factory change. `autopilot.debt` carries autopilot's calls by whether the person overturned them (`autonomy_counts()`' `autopilot_calls`). Every other key has `figures: []`. `test_tune_overall_rows` fails on a mend counted under two causes' totals as two mends, or on a red gate counted per attempt instead of per build.

R12. A key carries a `note` only while its fact holds: `light.reviewers` and `light.rounds` when the base branch's `[review] sensitive` is empty (`_sensitive()`), saying every run reviews at the full depth so `[light]` is never used; and `light.reviewers` when it is unset, saying the behaviour reviewer, and the test reviewer at Tier 2, are added. `test_tune_notes_only_what_holds` fails on a note shown when the fact doesn't hold, or missing when it does.

R13. `tune` exits 1, saying why on stderr and printing no `keys`, when the main checkout's `.sdlc/factory.toml` won't parse. With no base branch, or no `Close` commit yet, every figure taken from history is unmeasured with that one reason, and the exit is 0. `test_tune_refuses_a_config_that_won_t_parse` and `test_tune_with_no_history_says_why_once` fail otherwise.

R14. `factory.py tune --commit [--check] [--approved <key>]` runs, through `_sdlc(…, pinned=True)` from the main checkout, the `sdlc.py` of the factory's own version: `setup-commit [--check] [--approved <key>] .sdlc/factory.toml`. No other path is named. It prints that command's JSON as given and exits with its exit. It refuses, running nothing, in an agent's session (`SDLC_FACTORY_AGENT_SESSION`) and while autopilot runs (`autopilot_running()`). `test_tune_commit_names_the_factory_config_alone`, with a stand-in `_sdlc`, fails on any other argument list, a refusal skipped, or an exit changed.

R15. `plugins/factory/skills/tune/SKILL.md` is a writing skill under the plugin's invariants:
- its frontmatter `name: tune`, and a description over 80 characters saying when not to use it;
- `disable-model-invocation: true`;
- `allowed-tools` holding only `AskUserQuestion`, `Read`, `Edit`, `Grep`, `Glob`, and a `Bash(...)` rule each for `factory.py config` and `factory.py tune`;
- exactly one WAIT heading, asked in an `AskUserQuestion` dialog whose yes options' `preview` is the diff of `.sdlc/factory.toml` and each `dirty` path's diff from `tune --commit --check`.

It is added to `GATED`, `READS_CONFIG` (`[]`), `PREVIEW_NAMES` (`diff`) and `test_skills_were_found` in `tests/test_skills.py`. The existing skill tests (`test_skill_frontmatter`, `test_writing_skills_carry_exactly_one_wait_gate`, `test_every_wait_asks_in_a_dialog`, `test_every_wait_names_its_preview`, and the allowed-tools and bash-block tests) fail if any of these doesn't hold.

R16. Before its WAIT the skill runs only `factory.py config`, `factory.py tune` and `factory.py tune --commit --check`. After it, only `factory.py tune --commit`, with `--approved` on the pull-request path. `test_tune_skill_writes_nothing_before_its_wait` fails on any other `tune` form before the WAIT heading, or a bare `--commit` before it.

R17. The skill's rules hold:
- each proposal cites its figure and `n`;
- nothing is proposed from a `few` row, or from a key whose `figures` are empty unless the person asked about that key;
- a proposal that would lighten a review starts `lightens review:`, in the text and in the preview;
- the outlets are an edit to `.sdlc/factory.toml`, a seed for code a setting needs (printed as a `/sdlc:idea …` line the person types), or a gap in the plugin (printed as a `/sdlc:bug …` line naming nothing about the repo);
- with no edit to propose, it prints any seed and bug lines, asks nothing and writes nothing;
- the pull-request path, which only some runs take, lives in a side file the skill names.

The `checks.md` section `## The tune skill holds its rules` greps each of these phrasings in the skill and its side file, and exits 0 while they hold.

R18. `/sdlc-factory:tune` has an entry in `docs/FEATURES.md` and a `WAIT:` node on `docs/PROCESS.md`'s map, and `tune` (the factory's) is named among the factory's commands there. `test_every_fixed_term_has_an_entry` and `test_the_process_map_holds_every_stage_skill_and_wait` fail otherwise.

R19. The figures live in a new module, `plugins/factory/scripts/tuning.py`, loaded by path and bound to `factory.py`'s names as `factory`, like `holding.py`. Its docstring holds the rules: the window, the key-to-figure table, `few`, and that it proposes nothing. It defines no name `run_records` defines. `tests/test_modules.py`'s `FACTORY_BOUND` gains it, so `test_no_name_is_defined_twice_across_the_split` and the bound-module tests cover it, and `test_the_docs_point_to_the_new_modules` fails while AGENTS.md or the factory README's *Mechanism* doesn't name it.

R20. The docs say what changed:
- AGENTS.md's writing-skills list names the factory's `tune`;
- its factory paragraph says the factory commits through `landing.py` and through `tune --commit`'s `setup-commit` (*Contracts touched*), and names `tuning.py` among the bound modules;
- the factory README has a *Tuning the settings* part under *Configuration* naming `/sdlc-factory:tune`, `factory.py tune` and `--commit`;
- MACHINE.md's tuning advice names `/sdlc-factory:tune`.

The `checks.md` section `## The docs name the factory's tune` greps each, and `test_docs_spell_each_constant_as_the_code_does` fails on `TUNE_FEW`, `TUNE_WINDOW` or `LIGHTENS_REVIEW` named in a doc and spelled otherwise in the code.

R21. `./check.sh` passes.

## Design

### What this rests on (checked in the code)

- **Settings reached by `tune`.** `.sdlc/factory.toml`'s keys and defaults live only in the factory: `DEFAULTS`, `ROLES`, `FIXED_MODELS` and `SCALED` (`model_for()`), `EFFORT_KEYS` and `EFFORT_DEFAULTS` in `factory.py`, and `CONFIG`, `DEBT_WEIGHTS` and `RISK_WEIGHTS` in `autopilot.py`. Core knows only `[machine] slots` and `[ui]`, as copies. So the factory's `tune` lists them, and `sdlc.py tune` can't.
- **`max_runs` is not a setting.** The intent lists it among the settings, but it is `max_runs(cfg)`, worked out from `rounds`, `reviewers`, the joining reviewers and `GATE_FIXES`. `tune` prints it as a top-level `max_runs`, so a proposal to `rounds` or `reviewers` can say what it does to it. It is never a key.
- **The light depth's threshold** is `[review] sensitive`, a core key that `sdlc.py tune` already lists with the depth figures (`review.sensitive`'s rows, 561). The factory's `tune` doesn't list it again; R12's note is the only place it shows.
- **`round_check` and `land_rest`** are core `[commands]` keys that `sdlc.py tune` covers (the entry says so). Outcome 3 of the intent (core figures read through copies of core's parsing) has nothing left to do: every figure here comes from a factory run's own records.
- **The records are read by the shared reader.** `factory.py` already loads `scripts/run_records.py` from beside the `sdlc.py` of its own version (`_load_run_records()`), and that module holds every reader needed: `run_counts()`, `pipeline_counts()`, `spend_rows()`, `autonomy_counts()`, `machine_waits()` and `use_by_step()`. It takes `show(rel)` and `listing(rel)` callables and runs no git itself. No copy of core's parsing is needed, and none is made. (The intent's Affected names `plugins/factory/scripts/run_records.py`, but the module is core's `scripts/run_records.py`.)
- **The walk of landed changes exists.** `closes()` in `factory.py` already walks `Close` commits on the base branch's first-parent line for `escapes`, giving each change's own commit.
- **Edits only count once committed.** The base branch's `factory.toml` is what every run reads, for all of `reviewers`, `[light]`, `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`, `[land]`, `[autopilot]` and `[ui]` (`_base_factory()`, `_base_panel()`). Of the run settings, only `rounds` is the checkout's. An uncommitted edit therefore changes nothing, and it leaves the main checkout dirty, which `release` and `inbox-commit` refuse. So the yes commits.
- **The commit path exists.** `sdlc.py setup-commit` already commits `.sdlc/factory.toml` (`setup_writable()` lists `FACTORY_CONFIG`). It does so on the base branch in the main checkout, under `_main_lock()`, staging by literal path. Where `[git] land` is `"pr"`, it goes through the setup record's pull request (`closing._record_pr()`). Its subject is setup's (`Refresh the sdlc setup for <version>`), the same subject `/sdlc:setup tune`'s config edits land under.

### The pieces

**`tuning.py`**, the new module, is bound as `factory` like `holding.py` and holds the table and the arithmetic:

- `tune(main) -> dict`. It:
  - takes `load_config(main)` and the warnings;
  - reads the main checkout's `.sdlc/factory.toml` (`CONFIG_FILE`) as TOML for `set`;
  - flattens the key list (R2);
  - walks `closes(main, base)` for the newest `TUNE_WINDOW` names;
  - builds `show`/`listing` over `<work_rel>/<name>` at each change's commit (`git show <commit>:<path>` and `git ls-tree -r --name-only`, through `factory._git`, as `retro._records_at()` does in core);
  - reads each change once with `run_counts()`, `pipeline_counts()`, `spend_rows()` and `autonomy_counts()`;
  - fills each key's `figures` from `FIGURES`, the table below.
- `_row(figure, value, n, of, why)`, the row of R4, with `few` from `TUNE_FEW`.
- `LIGHTENS_REVIEW`, `TUNE_WINDOW = 30` (core's `ARCH_LOOKBACK`, the same window `sdlc.py tune` shows) and `TUNE_FEW = 5` (the count measured fit needs before it trusts a step's history).

The module proposes, ranks and scores nothing. Judgement is the skill's, as with `sdlc.py tune` (`retro.tune()`'s docstring).

**`factory.py`** registers `tune`, adds `"tune"` to `HELP_ORDER`, and holds `cmd_tune()`. With no flag, `cmd_tune()` prints `tuning.tune()` a key a line, the same printer shape as core's `cmd_tune()`. With `--commit`, it runs `_sdlc(["setup-commit", *flags, ".sdlc/factory.toml"], main, pinned=True)` and passes the JSON and exit through, after the agent-session and autopilot refusals (R14).

**`run_records.spend_rows()`** gains `effort` on each row (R8). The field is additive: the retrospective reads none of it.

### Which figures each key gets (`FIGURES`)

| Key | Figures | Reader |
| --- | --- | --- |
| `reviewers` | per role: `- CHANGE:` lines asked for, dropped by the arbiter, kept share; spend per change for that role; one fixed unmeasured row, the escapes it let through, "run `/sdlc-factory:eval`" | `run_counts()` `reviews`, `spend_rows()` |
| `light.reviewers` | the same, over light runs; the builder's skips per role | `run_counts()`, `pipeline_counts()` `depth`, `skipped` |
| `rounds`, `light.rounds` | rounds per change at that depth, median and p85; changes that reached the value as set now; READY and ESCALATE | `run_counts()` `rounds`, `decision`; `pipeline_counts()` `depth` |
| `models.<role>` | the role's dollars and agent minutes per change, by model | `spend_rows()` |
| `effort.<role>` (the 12 roles) | the same, by effort | `spend_rows()` with `effort` |
| `machine.slots` | waits per change by cause; cores used against share, by step | `machine_waits()`, `use_by_step()` |
| `land.batch` | train sizes; ejections by cause | `pipeline_counts()` `train_size`, `ejections` |
| `land.moves` | base moves per landed change | `pipeline_counts()` `moves` |
| `autopilot.debt` | autopilot's calls, overturned or kept | `autonomy_counts()` `autopilot_calls` |
| `overall` | red round gates per build; mends by cause and by role; spend per factory change | `pipeline_counts()` `builds`, `autonomy_counts()`, `spend_rows()` |
| every other key | `[]`: this version has no figure for it | none |

This answers the intent's first open question. The keys with figures today are the panel, the rounds, the models and efforts, the machine's slots, the batch and the moves. `mode`, `[park]`, `[patch]`, `[evidence]`, `land.auto`, `land.behind`, `land.probe`, `[ui]`, the effort case keys and the other autopilot keys show `[]` until a record holds something for them.

### Which keys can lighten a review (`LIGHTENS_REVIEW`)

These are the keys whose change can make a review or a landing check less. The panel and its rounds; every role's model and effort, since a weaker model or lower effort on a reviewer, the arbiter or the approver reviews less; `patch.review_lines` (a higher bar reviews fewer patch rounds); `land.auto`, `land.behind` and `land.probe` (what stops a batch approving itself); the `[ui]` keys that turn UI review on or narrow it; and autopilot's `enabled`, `guards`, `debt`, `risk` and weights, which bound what lands with no person reading it. `mode`, `[machine]`, `[park]`, `[evidence]`, `land.batch`, `land.moves`, `ui.url`, `ui.timeout`, `ui.fixture`, `autopilot.parallel` and `autopilot.wait` change cost or time, not what is checked. The script marks the keys; the skill judges whether a given edit lightens a review, as `/sdlc:setup tune` does.

### The skill

`/sdlc-factory:tune`, from the main checkout:

1. **Step 0** (reads only): `factory.py config`, then `factory.py tune`. A long output saved to a file is `Read` whole, as setup's `tune.md` says.
2. **Draft.** Read the figures and the files a proposal would touch, then draft each proposal through one of the three outlets, citing its figure and `n`. Nothing comes from a `few` row. `lightens review:` comes first where it applies.
3. **With an edit**, run `factory.py tune --commit --check`, which writes nothing. `<commit>` is `commit it as "<subject>"`. With `land` `pr`, the side file `pr.md` says to use the JSON's `commits` word for word, and what follows.
4. **WAIT.** Ask `Edit .sdlc/factory.toml as shown, then <commit>? (yes / change one / leave one out)` in the dialog, the preview the diff (R15).
5. **After the yes**, `Edit` the file exactly as approved, run `factory.py tune --commit` (with `--approved <approves>` on the pull-request path), and report the commit's subject and short sha, or the pull request's URL. A pull request is brought in by `/sdlc:setup` once merged, as for any setup refresh. Then print the `/sdlc:idea` and `/sdlc:bug` lines.

With no edit, the skill prints those lines and stops. It never edits `.sdlc/config.toml`: that is `/sdlc:setup tune`'s.

### Edge cases

- **The main checkout's file differs from the base branch's.** `load_config()`'s warnings say so, and `tune` passes them through in `warnings`. `set` reads the main checkout's file, the one the skill edits.
- **An empty base `[review] sensitive`.** Every run is full, so light figures are unmeasured ("no light run in the window"), and R12's note says why.
- **A closed change with no `decision.md`** was built by hand: it counts in `by_hand` only.
- **A `costs.jsonl` row with no `effort`** (from before 454) counts under effort `unknown`, never under the default.
- **A change dropped through a pull request** has no `Close` commit, so `closes()` never yields it.
- **A rerun after a yes whose commit refused.** The file is already edited. `--check` shows it as `dirty` in the preview, and the next yes commits it.

### Boundaries

- **Always:** read-only up to the yes (git reads and files, no agent, no host command, no network); every figure with its `n`; one commit naming `.sdlc/factory.toml` alone, through core's `setup-commit`.
- **Ask first:** every edit to `.sdlc/factory.toml`, in the one WAIT, with `lightens review:` leading any edit that could make a review less.
- **Never:** edit `.sdlc/config.toml`, the register, a change folder or any other file; file a seed or a bug itself; run under autopilot or in an agent's session; push but through setup-commit's own pull-request path behind the yes that names it; propose from a `few` figure.

## Contracts touched

- **`factory.py` never imports `sdlc.py`** (AGENTS.md, *The factory*). This design stays inside it. `tune` reads records through `run_records.py`, which the factory already loads by path from its own version's `sdlc`, and commits through `_sdlc()`, a subprocess, as landing does.
- **⚠ "`landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`"** (AGENTS.md, *The factory*). **This design needs that sentence to change.** `tune --commit` is a second place the factory makes a commit happen, through `sdlc`'s own `setup-commit`. The commit is still core's code, under `_main_lock()`, naming one path that `setup_writable()` already allows. But it is a new way for the factory to write to the base branch, and that is your decision, not a side effect. The alternative, leaving the edit uncommitted, is under *Alternatives rejected*. If you say no, R14 and the commit half of the skill go, and the skill prints the `git add .sdlc/factory.toml && git commit` line instead.
- **Only the named steps push** (`tests/test_skills.py::test_only_the_named_steps_push`). No new push. On the pull-request path, `setup-commit` pushes the setup record's own branch through `closing._push_record()`, as `/sdlc:setup` does, behind a question whose `<commit>` is the JSON's `commits` word for word. The skill has no `push` rule and runs no `git push`.
- **A writing skill has exactly one WAIT, asked in a dialog, with its preview** (*Invariants*, Skills). R15 and R16 hold it, through the existing parametrized tests once the skill joins their lists. AGENTS.md's list of writing skills gains the factory's `tune`.
- **Every script call is `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py`; each skill runs `config`; narrow `allowed-tools`.** The skill runs `factory.py config` and `factory.py tune` only, each with its own `Bash(...)` rule, written as run.
- **Writes before a WAIT.** None is added. `tune --commit --check` is `setup-commit --check`, which writes nothing and holds no lock.
- **`.sdlc/factory.toml` is the host's, edited only behind a yes.** It is written only after the WAIT's yes, exactly as the preview showed. A committed edit reaches every open change at once, which is the existing rule for the base branch's file.
- **`run_records.py` is pure and the one reader of a run's records.** It gains one field, and stays pure. `tuning.py` parses no record itself (R19, and `test_no_name_is_defined_twice_across_the_split`).
- **Mechanism vs. policy, and the boundary between plugins.** `sdlc` never runs `factory.py` and doesn't learn the factory's keys. Setup's `tune.md` still says never to edit `.sdlc/factory.toml`, which stays true of `/sdlc:setup`.
- **Windows.** No new subprocess but `_sdlc()`, which already names `encoding="utf-8"`. No `write_text`. Paths shown are `as_posix()`.
- **The review doc's failure classes this design is built against:**
  - *A new rule blind to a kind already there*: R6's pre-arbiter runs, R8's rows with no `effort`, and the edge cases above each have a test.
  - *A doc's claim the change made false*: R20 covers AGENTS.md's commit sentence, the module list and MACHINE.md.
  - *A commit that stages what the change didn't write*: `setup-commit` stages by literal path, and only the one path is named.
- **O7, the skill's tokens.** `SKILL.md` holds the steps alone. What only a pull-request host needs is in `pr.md`. What each field means is in `tune`'s JSON and `tuning.py`'s docstring, not restated.

## Alternatives rejected

- **Extend `sdlc.py tune` and `/sdlc:setup tune` to cover `.sdlc/factory.toml`.** Core would need the factory's keys, defaults, roles and model rule. Those live only in `factory.py` and `autopilot.py`, and core may not load either (`test_sdlc_loads_nothing_from_plugins`). Copies pinned by tests would put the factory's policy in core.
- **A new `sdlc.py` command that works out the factory's figures for the factory to map.** It would put the factory's tuning policy in core. The factory already holds both halves: the walk (`closes()`) and the shared reader (`run_records`).
- **The intent's "factory's own copies of the core's parsing".** No parsing needs copying: `run_records.py` is already shared, by design (495), and a copy would be refused by `tests/test_modules.py`.
- **Leave the approved edit uncommitted, for the person to commit.** Every run reads the base branch's committed file, so the edit would do nothing until committed. Meanwhile it dirties the main checkout, which `release` and `inbox-commit` refuse. It's the fallback if you decline the contract change above.
- **Commit with a new factory commit path, or with git from the skill.** Either would make a third way to write the base branch, with no main lock and no pull-request path. Allowing `git commit` in a skill's `allowed-tools` grants a write unasked.
- **File the seeds behind the same yes, as `/sdlc:setup tune` does.** That needs two more pass-throughs (`next-entry` and `inbox-commit`) and setup's ordering rule (seeds first, since `inbox-commit` refuses beside a config edit). The factory's `eval` and `review` already hand the person a line to type. Left as a question below.
- **Subtraction: remove or fold settings instead of tuning them.** For example, drop `[light] rounds`, or fix the models. No figure yet shows a default wrong. Removing a key is breaking for every host that sets one (`FACTORY_KEYS`, `REMOVED_KEYS` and drift), and the intent's problem is settings no one revisits, not settings that shouldn't exist. `tune` is how a removal would be argued for later.
- **The script proposing values by threshold.** The judgement stays the model's, read against the code and the figures, as `sdlc.py tune` leaves it. Only `few` is fixed in the script, since it is a fact about `n`, not a judgement.
- **Read the live machine history (`sdlc-factory-machine-history.jsonl`) or the last eval report for figures.** Neither is in the closed changes' window, so their figures would cover a different span than every other row. The eval report is named instead, in `reviewers`' fixed unmeasured row.
- **Put the figures in `factory.py` itself.** It already runs past 15,000 lines. The factory puts each job in a module bound to its names, with its docstring as the rules.

## Verification

- `./check.sh`: ruff, the format check, pytest (with `tests/test_factory_tune.py`, the run-records test for `effort`, and the updated skill, module and feature-map tests) and `claude plugin validate --strict` all pass, and pytest collected more than zero tests.
- `uv run --quiet --script plugins/factory/scripts/factory.py tune`, from the main checkout:
  - it prints `{"window": …` on the first line, then a key a line under `"keys"` and an `"overall"` row a line, `"max_runs"` and `"warnings"`, and exits 0;
  - every key of `DEFAULTS`, `models.*`, `effort.*` and `autopilot.*` appears once;
  - `git status --porcelain` is unchanged after the run.
- `uv run --quiet --script plugins/factory/scripts/factory.py tune --commit --check`, from the main checkout with `.sdlc/factory.toml` unedited: it prints `setup-commit`'s JSON with an empty `commit` and no refusal, and writes nothing.
- `bash` on each `checks.md` section (`## The tune skill holds its rules`, `## The docs name the factory's tune`): each exits 0.
- **The person's:** run `/sdlc-factory:tune` in a session from this repo's main checkout. Check that:
  - each proposal cites a figure and its `n`, none comes from a `few` row, and one that would lighten a review starts `lightens review:`;
  - the dialog's preview is the diff of `.sdlc/factory.toml`;
  - after a yes, one commit `Refresh the sdlc setup for <version>` holds `.sdlc/factory.toml` alone (`git show --stat HEAD`);
  - with nothing worth changing, it asks nothing and `git status` is clean.

This is a model session in the person's own Claude Code, so no unattended check runs it.

