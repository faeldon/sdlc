---
id: 485
slug: supervisor-keeps-the-person-oriented
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 485 — The supervisor keeps the person oriented: where things stand and what's next, led by the person's ranked instructions · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

I checked each of these assumptions in the code on the base branch:
- **The ledger.** The supervisor ledger is `sdlc-factory-supervisor.jsonl` in the git common dir, holding `line` and `close` rows. `factory.py` reads it with `read_instructions()` and `instruction_state()`, and core reads it through pinned copies in `scripts/factory_records.py` (`tests/test_modules.py::test_the_instruction_readers_are_the_factorys`).
- **Agent sessions load the factory's hooks.** Every session `_claude()` starts carries `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`, `factory.py` ~10424). Each one loads the factory plugin through `--agent sdlc-factory:<role>`.
- **Hooks today.** The factory has no hooks file. Core's one hook is pinned by `test_sdlc_loads_nothing_from_plugins`, which reads only the repo root's `hooks/`.
- **The prompts folder.** `tests/test_prompts.py` asserts that every `plugins/factory/prompts/*.md` is a key of `factory.PROMPT_PARTS`, the prompts the script sends to agents.

The prompt's requirements (R16 to R28) are each checked by a `## ` section of the change's `checks.md`, using `test -f` and `grep -q` only. These are acceptance checks under the process doc's *Acceptance*: they run at landing and never join the suite, so the intent's "no test of the prompt's wording" holds. Each section greps for the phrases its requirement names, so the builder writes them as named.

1. R1. `factory.py instruct`, given none of `--close`, `--list`, `--set` or `--hook`, writes a `line` row from `.sdlc/reports/instruction.md`. The words may run over any number of lines. They are stripped at both ends and kept byte for byte otherwise, and the words file is removed. `--names` is optional, and a line without it gets `names: []`. Check: `tests/test_supervisor.py::test_instruct_takes_words_of_any_length_with_no_names` fails if a two-line words file or a call without `--names` is refused, or if the stored words differ from the file's.
2. R2. A `line` row written now carries every key the earlier reader required: `id`, `at`, `by`, `words`, `names` (a list), `until` (`null`) and `points` (`[]`). It also carries `rank`, a whole number of at least 1 or `null`, and `check`, text or `null`. An older reader therefore reads it without a problem. Check: `test_a_new_line_reads_under_the_old_keys` asserts the keys and types, and that `read_instructions()` reports no problem.
3. R3. `--rank <n>` ranks a new line; leaving it out writes `rank: null`. Each of these refusals writes nothing to the ledger, leaves the words and check files as they were, and exits 1 with `refusals`:
   - no words file, or an empty one;
   - a `--rank` that isn't a whole number of at least 1;
   - a `--names` entry that is neither a change number nor a seed id;
   - a run inside an agent's session.
   Check: `test_instruct_refuses_and_writes_nothing`, parametrized over these cases.
4. R4. The how-to-check words are optional. They are read from `.sdlc/reports/instruction-check.md` in the main checkout and written as the line's `check`, stripped, and the file is removed. With no file, or an empty one, `check` is `null`. The script never checks what the words name. A command or a path outside the repo is kept exactly as given, since the only guard is on who writes, not on what a check names. The output gives `id`, `words`, `rank`, `check` and `names`. Check: `test_instruct_keeps_the_how_to_check_words_as_given` writes check words naming `../other-repo/plan.md` and a command not in the repo, and fails if they are refused or changed.
5. R5. `instruct --set S<n>` appends a `set` row (`{"kind": "set", "id", "at", "by": "person", ...}`) holding only what was given: `--rank <n>`, `--rank none`, a check file, or both. When several `set` rows give the same field for a line, the latest wins, and nothing earlier is rewritten. It refuses, writing nothing:
   - inside an agent's session;
   - for an id with no line, or a closed one;
   - with nothing to set;
   - with a bad rank.
   Each refusal is decided under the ledger's lock, as `--close` already is. Check: `test_set_reranks_and_never_rewrites` checks that the earlier bytes are a prefix of the new file, that the latest rank and check are the ones read, and that each refusal leaves the bytes unchanged.
6. R6. `--until` and `--points` are removed from `instruct`, together with the checks only they used (`_point_refusal()`, `POINT_RE`). The parser's flags are exactly `--close`, `--hook`, `--list`, `--names`, `--rank` and `--set`, and none of them takes the person's words. Check: `test_no_flag_takes_the_persons_words`, its list updated.
7. R7. Lines written before this change read as before: their words unchanged, `rank: null`, `check: null`. An old `until: lands:<NNN>` line still reads closed once that change's `Close` commit is on the base branch, and still reads `stale` when its change is gone, so no line history already closed reopens. Checks: `test_a_line_closes_when_its_change_lands` and the `tests/test_status.py` tests, both unchanged, plus a new `test_an_old_ledger_reads_unranked`.
8. R8. `instruction_state()`, in both copies, orders lines with the ranked ones first, by rank and then by the number of `S<n>`, followed by the unranked ones by `S<n>`. `instruct --list`, `status --json`'s `instructions`, the board's `state()` and `instruct --hook` list open lines in that order. A ledger with no ranks keeps today's order. Checks: `test_list_puts_ranked_lines_first`, `tests/test_status.py::test_status_lists_ranked_lines_first` and `tests/test_board.py::test_the_state_lists_ranked_instructions_first`.
9. R9. `read_instructions()`, in both copies, reads `set` rows. A row is a problem, counted and skipped, when its `rank` is neither a whole number of at least 1 nor `null`, or its `check` isn't text. The same applies to a `line` row that carries either key. A `set` row naming no line is ignored. Check: `test_the_instruction_readers_are_the_factorys`, its `INSTRUCTION_TEXTS` extended with ranked lines, `set` rows (good, wrongly typed and orphaned) and multi-line words. It fails if the two copies disagree.
10. R10. `/sdlc:status`'s *Your instructions* prints each open line in R8's order:
    - the id, then `#<rank>` when ranked, then the first line of the words;
    - each further line of the words indented beneath it;
    - `· names …`, `· until …` and the pointers only when present;
    - the how-to-check words on a line of their own when present.
    An unranked line with names, `until` and pointers prints as it does today. Checks: `tests/test_status.py::test_status_prints_rank_words_and_check`, and `test_status_lists_the_open_instructions`, unchanged.
11. R11. The board's `state()["instructions"]` carries `rank` and `check` on each line, in R8's order. The band, `instructionsBand()`, shows a ranked line's rank and leaves out each part a line lacks. Every node is built with `h()`, never `innerHTML`. The band lists every open line, ranked or not. Check: `tests/test_board.py::test_the_state_lists_ranked_instructions_first`, which also reads the band's source as the existing test does.
12. R12. `instruct --hook`:
    - Inside an agent's session (`AGENT_SESSION_ENV` set), it prints nothing.
    - Outside one, it prints plain text, not JSON: a line telling the session to read `prompts/orienting.md` again, by its full path in the running plugin; then the open lines in R8's order (id, rank when ranked, words), or that none is open; then any problem reading the ledger.
    - It exits 0 always: with no ledger, with an unreadable one, and outside a git repo, where it prints the pointer alone.
    - It writes nothing and opens no lock.
    Check: `test_the_hook_points_back_and_is_silent_in_an_agents_session` fails on any output inside an agent's session, any non-zero exit, or any write to the git common dir.
13. R13. `plugins/factory/hooks/hooks.json` holds a `description` and exactly one hook: `SessionStart`, matcher `compact`, command exactly `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --hook`, timeout at most 30. There is no `PreToolUse` and no other event. Checks: `tests/test_skills.py::test_the_factory_has_one_hook_after_a_summary`, and `claude plugin validate --strict plugins/factory` in `./check.sh`.
14. R14. `prompts/orienting.md` is a prompt the session reads, never one the script sends. `factory.py` names it in a new `SESSION_PROMPTS = ("orienting",)`, never a key of `PROMPT_PARTS`. The every-file test asserts that the folder's stems are exactly `PROMPT_PARTS` together with `SESSION_PROMPTS`. The existing `test_prompt_files_hold_no_path` globs the folder, so it covers the new file. Check: the updated assertion in `tests/test_prompts.py`, which fails if the file is removed or an unknown file is added.
15. R15. The ledger still never acts. `start`, the hold and the landing decide the same whatever ranks or check words it holds. The `instructions` lists of `start`, the seed start and the landing's `released` still show only the lines whose `names` include the change or seed, so a line with no names never appears there. Checks: `test_a_line_changes_nothing_start_decides`, extended with a ranked line with no names, and `test_start_names_the_lines_about_the_change`, unchanged.
16. R16. *The orienting prompt* (`checks.md`) checks four things:
    - `plugins/factory/prompts/orienting.md` exists, with the two parts `## Reading and judging` and `## The person's session`.
    - Its note before the first part says it covers `keeping the person oriented`, one of the supervisor's duties, and that running the agents stays in `the build and land skills`.
    - `plugins/factory/skills/build/SKILL.md` and `plugins/factory/skills/land/SKILL.md` each name `prompts/orienting.md`.
    - `plugins/factory/README.md` names it as the first prompt a session reads, not one `factory.py` hands an agent.
17. R17. *What to read* (`checks.md`) checks that the first part has `### What to read`, which names `status`, `sweep`, `train` and `instruct --list`, and each instruction's own how-to-check words. It also checks for `### Status is one input`, which says `` `status` is one input, never the answer `` and that the supervisor `doesn't explain where its pick differs`.
18. R18. *Counted and read* (`checks.md`) checks for `### Counted and read`. It says to keep `what a command counted` apart from what the supervisor read elsewhere, which always says `where it read it and when`.
19. R19. *The order of picks* (`checks.md`) checks for `### The order of picks`, holding a numbered list whose items begin, in order:
    - `1. An answer the person owes`
    - `2. A step only the person can run`
    - `3. Landing`
    - `4. A bug that blocks a lane`
    - `5. The next seed that serves a ranked instruction`
    - `6. Outside work`
    - `7. Releases`
    Each item is grepped with its number, so the order is checked.
20. R20. *Landing now or waiting* (`checks.md`) checks for `### Landing now or waiting`, a judgment that weighs the host's `deploy` and `cleanup`, `the change's nature`, `what waits on it`, `where they really are` (the changes in flight), the host's `landing gate` time, `the machine's load` and `whether the person is leaving`. It says the scripts supply facts, `never a forecast or a rule`.
21. R21. *Noise to filter* (`checks.md`) checks for `### Noise to filter`: a repeated version note said `once a session`, and a long preview summarized as what changed, `the full file named`.
22. R22. *When to update* (`checks.md`) checks two headings:
    - `### When to update` names the triggers (`an agent, gate, check or train ends`, something `filed, decided or answered`, `the person asks`) and says `never by polling`.
    - `### When nothing changed` says it is `one line`, `never the list again`, with an example line.
23. R23. *The update* (`checks.md`) checks for `### The update`, which describes and shows three parts:
    - `Focus`: the ranked lines in rank order, each with where it stands. A line the person marked done is `ticked once, then gone`.
    - `Where things stand`: `three to six bullets`, each naming the focus item it serves `or none`.
    - `Next for you`: a checklist of exact commands, with `!` on those only the person can run, and the items done since the last update `ticked once`.
    It also checks for a fenced example in the intent's shape, with the three headings and a counted fact apart from a fact read elsewhere (`(counted)` and `read <time>`), whose names and numbers are neutral. `tests/test_nothing_local.py` already fails on a project's name.
24. R24. *Standing instructions* (`checks.md`) checks for `### Standing instructions`. An unranked line is `applied as written` and named in an update `only when it changes what the supervisor does`, with an example. It is `never listed in every update`, and the board and `instruct --list` show them all.
25. R25. *How to check* (`checks.md`) checks for `### How to check`. The supervisor drafts the how-to-check from what the repo already has, shows it to the person, and follows it at each update. It may name any command or file, `outside the repo` included. `Nothing guards what it runs or reads`: the repo's scripts refuse what they should, and the person allows a write outside the repo.
26. R26. *Recording instructions* (`checks.md`) checks for `### Recording instructions`:
    - an instruction is recorded `only on the person's words`;
    - every write stays `behind its own question`;
    - `only the person marks one done`, though the supervisor may propose it;
    - a rank is the person's to give or change, through `instruct --set`.
27. R27. *Claude Code's own features* (`checks.md`) checks for `### Claude Code's own features`:
    - `/goal` may hold a bounded stretch the person sets, and a self-paced `/loop` may be a fallback heartbeat, `both optional`, both the person's to start;
    - the `task list` is not used: it is off on current models and isn't a record;
    - the reply's markdown `checkboxes` render *Next for you*.
28. R28. *After a summary* (`checks.md`) checks for `### After a summary`, which says to `read this file again` after a context summary, with the open instructions the hook prints.
29. R29. *The docs say the new instruct* (`checks.md`) checks three things:
    - None of `AGENTS.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`, `plugins/factory/README.md` and the factory's skills still holds `instruct --names <ids> --until` or `--points <pointer>`.
    - `plugins/factory/README.md` and `docs/REFERENCE.md` name `instruct --set` and `--rank`.
    - `AGENTS.md`'s factory paragraph and the factory README name the `compact` hook and `instruct --hook`.
29. R30. `plugins/factory/prompts/orienting.md`'s *Reading and judging* part has a `### One change or several` section, beside `### Landing now or waiting`, saying that before filing a seed or drafting an intent the supervisor decides whether the work is one change or several: parts that would `pass or fail together` stay together; it splits `only where` one part's `open calls`, `contract or sensitive-path risk`, or `need for the person's eyes at landing` would `hold the others back`; `size alone is never a reason`, and `small related parts`, such as nits, `stay grouped`; landing `joins what was split back into one train` when their timing lines up, so a split `costs reviews and stops but not gates`. Checked by a `checks.md` section using `grep` only. (added by D2)

## Design

**The prompt.** The new file is `plugins/factory/prompts/orienting.md`, in prose:
- **Top.** A `# Keeping the person oriented` title, then a short note saying what the file covers and who reads it (R16).
- **`## Reading and judging`.** Written so it could later be handed to an agent unchanged: it says what to read and how to judge, never what to run in the person's place. Its sections are `### What to read`, `### Status is one input`, `### Counted and read`, `### The order of picks`, `### Landing now or waiting` and `### Noise to filter` (R17 to R21). Landing now or waiting takes in the retired seed 2026-12-20-20.
- **`## The person's session`.** Its sections are `### When to update`, `### The update`, `### When nothing changed`, `### Standing instructions`, `### How to check`, `### Recording instructions`, `### Claude Code's own features` and `### After a summary` (R22 to R28).

The phrases R16 to R28 name are the anchors the `checks.md` sections grep for. The prose around them is the builder's.

The example in *The update* follows the intent's shape with neutral content, much like this:

```
Focus
- [ ] S4 Reopened drafts, phase 1: 4 of 6 seeds landed; 012 building, round 2 (counted)
        plan: 7 decisions open, 4 decided today (from the plan, read 10:40)
- [x] S2 Get 010 landed: done today

Where things stand
- **010** (S2): gate green, reviewers on round 1
- **008** (no focus): landed and deployed; you ran the deploy

Next for you
- [x] Ran the deploy for 008
- [ ] 1. Land 010 now: alone on main, nothing else close to ready
- [ ] 2. `! ./deploy.sh 011` from main
```

The *When nothing changed* example is one line, such as "Nothing needs you; 010's reviewers still running". The *Standing instructions* example is "not deploying the docs site: S1". No project, host command or host change number from another repo appears (`tests/test_nothing_local.py`).

**The skills.**
- **`build/SKILL.md`, the queue paragraph.** Its paragraph *What the person said about the queue…* now names `prompts/orienting.md`: read it at the session's first build and after a context summary, and give the update it describes.
- **`build/SKILL.md`, *Words about the queue*.** Rewritten for the new `instruct`:
  - `Write` the person's words, as given and of any length, to `.sdlc/reports/instruction.md`.
  - `Write` the check words, drafted and shown to the person, to `.sdlc/reports/instruction-check.md`.
  - Run `instruct [--rank <n>] [--names <ids>]` and say back what it reports. Use `instruct --set S<n> --rank <n|none>` when the person re-ranks, and `--close` only when they say a line is done.
  - Never put words on a command line, never edit the ledger, and record the mechanism first (`hold`, `tell`, `After:`), as today.
- **`land/SKILL.md`, Step 0.** The note names `rank` and `check`, drops `until` and `points`, and names `prompts/orienting.md` for the update after the train ends.

Both skills already have `Read` and an `instruct *` rule, so `allowed-tools` doesn't change.

**The ledger.** Copied into `factory_records.py` where marked:
- `INSTRUCTION_LINE_KEYS` stays as it is, and writers always fill it: `names` may be `[]`, `until` is `None`, `points` is `[]`.
- **New optional keys.** `rank` (an `int` of at least 1, not `bool`, or `None`) and `check` (`str` or `None`), type-checked when present (copied).
- **New `set` row.** It needs `id`, `at` and `by`, plus one or both of `rank` and `check` (copied).
- **`instruction_state()`.** It applies `set` rows in file order, the last winning per field, ignoring an orphan. It adds `rank` and `check` to each line and sorts as R8 says (copied). Its `lands:` reading of old rows is unchanged, so `INSTRUCTION_UNTIL_RE` stays.
- **The readers' keys.** `open_instructions()` and core's `instructions()` return `rank` and `check` too.
- **`append_instruction()`.** It numbers only `line` rows. `--set` passes a `refuse` callback, as `--close` does.

**The command.**
- **`cmd_instruct(root, names, rank)`.** It reads the words file (no one-line limit) and the optional check file, validates `names` and `rank`, appends the line, and removes the files it read (438's handling). It never reads, resolves or runs what the check words name.
- **`cmd_instruct_set(root, ident, rank)`.** It reads the check file, refuses as R5 says, appends the `set` row, and removes the check file.
- **`cmd_instruct_hook(root)`.** It prints R12's text with `print`, never `emit()`, guards every read, returns 0, and reaches `orienting.md` through `PROMPTS_DIR`. Outside a git repo, `main()`'s `repo_root()` must not stop it. How is the plan's to choose, for example `cli_instruct` handling `--hook` from a guarded root.
- **`cli_instruct`.** It keeps `--close`, `--list`, `--set` and `--hook` in one exclusive group, no longer `required`. With none of them it adds a line. It refuses `--names` and `--rank` with `--close`, `--list` or `--hook`, and `--names` with `--set`.

**Status and the board.**
- `instruction_line()` builds R10's lines.
- `board.html`'s `instructionsBand()` builds `h()` spans: `#<rank>`, the words, then each part the line has. The band's spans get `white-space: pre-line` so words keep their line breaks.
- `board.py` passes `sdlc.instructions()` through unchanged.

**The hook.** `plugins/factory/hooks/hooks.json` follows the shape of core's hooks file, with matcher `compact`. A `SessionStart` hook's stdout joins the session's context, so the pointer and the open lines reach a session whose skill text the summary cut. An agent's session gets nothing, because the script, not the hook's shell, reads `AGENT_SESSION_ENV`.

**Docs.**
- `plugins/factory/README.md`: *Your instructions about the queue*, and a sentence in its prompts section about `orienting.md`.
- `docs/REFERENCE.md`: *Your instructions* (~884) and the factory entry (~2444).
- `docs/FEATURES.md`: line 82's `instruct` entry, plus the hook if `tests/test_feature_map.py` asks for its file.
- `AGENTS.md`: the factory paragraph's `instruct` clause, with the `compact` hook and `instruct --hook`.

**Edge cases.**
- A check file left by a refused `instruct` attaches to the next line. The output reports `check`, and the skill says it back, so the person sees it.
- Two lines with the same rank sort by id, and the script never renumbers.
- A ledger holding only `set` rows lists nothing.

## Contracts touched

- **The supervisor ledger's row format** (a file the plugin writes, read by core through a pinned copy). This is in *Always Tier 2*: it changes what an existing host file means. The design keeps it additive:
  - every key an old reader requires is still written;
  - an older reader reports a `set` row as one problem line and skips it, which happens only in a mixed install, since the two plugins release together;
  - nothing is migrated, and nothing closed reopens (R7);
  - both copies change together, pinned by R9.
- **`instruct` records and never acts; the person's write; refused in an agent's session.** `--set` and `--close` refuse in an agent's session the same way. `--hook` writes nothing. R15 pins that `start`, the hold and the landing ignore the ledger.
- **What a how-to-check may name.** The intent says nothing guards it, so `instruct` stores it unread (R4). The supervisor follows it in the person's session, where every command still runs behind Claude Code's own permission prompts and the repo's scripts refuse what they should. No new allow rule or guard is added.
- **The person's words never go on a command line.** The words and the check words each go through a file under `.sdlc/reports/`, which ignores itself, and no flag takes text (R6).
- **Writes before a WAIT.** `instruct` and `--set` are the person's own asked-for writes, as `instruct` is today. None joins the eight.
- **Core never runs `factory.py`.** Core only reads the ledger through `factory_records.py`, and the hook is the factory's own.
- **The plugin's one hook.** Core's `hooks/hooks.json` is untouched, and `test_sdlc_loads_nothing_from_plugins` still holds. `sdlc`'s manifest has no `hooks` key, so its cached copy never loads `plugins/factory/hooks/`. The factory's one hook is pinned by R13.
- **Nothing about a project.** `orienting.md`'s example uses neutral names and numbers (R23).
- **Windows.** The hook runs `uv run --script` exactly as core's does. `--hook` prints through `_utf8_streams()`, and test files are written with `newline="\n"`.
- **Autopilot's own-code guard.** `FACTORY_OWN` already covers `prompts/`. `hooks/` stays out, since no step of a run executes the factory's hook. No guard changes.

## Alternatives rejected

- **Keeping `--until` as plain words.** The words say when an instruction ends, and the person marks it done. A second free-text field would duplicate them. Old values still read and show.
- **Reading old `lands:` rows as words only.** That would reopen lines a landing already closed in the one repo using instructions.
- **A re-rank as a new `line` that closes the old one.** It changes the id the person knows the line by and repeats the words. A `set` row keeps the id.
- **Renumbering the others when one rank moves.** That is the script deciding order. Ties sort by id instead.
- **Dropping `--names`.** `start`, the seed start and `released` use it to show the person's words beside the change they are about. Making it optional is enough.
- **A suite test of the prompt's wording.** The intent's constraint forbids it, and only a deliberate edit breaks it. Each part is an acceptance check in `checks.md` instead.
- **A hook whose shell checks `$SDLC_FACTORY_AGENT_SESSION` and `echo`es the path.** That is logic in a shell line with no testable seam. `instruct --hook` puts it in the script.
- **A hook naming only the file.** The ledger is what drifts after a summary, and the script reads it for free.
- **`orienting.md` as a skill's side file.** Two skills name it, and it may later become an agent's prompt. `SESSION_PROMPTS` keeps the every-file test honest.
- **A new command** (a brief, a progress counter, goals in the direction doc) or Claude Code's task list. The intent rules these out. The existing commands give the facts, `/goal` and `/loop` stay the person's to start, and the judgment stays in prose.
- **The subtraction, only skill text.** A skill's text is cut after a summary. One file that can be reread, plus the hook, is the smallest thing that survives it.

## Verification

```bash
./check.sh
```

A healthy run: ruff and the formatter are clean, pytest passes with today's expected skips, and both `claude plugin validate --strict .` and `claude plugin validate --strict plugins/factory` pass. The last of these validates the new `hooks/hooks.json`.

Focused runs while building:

```bash
uv run --group dev pytest -q tests/test_supervisor.py tests/test_status.py tests/test_modules.py::test_the_instruction_readers_are_the_factorys tests/test_prompts.py tests/test_skills.py -k "instruct or instruction or hook or prompt"
uv run --group dev pytest -q tests/test_board.py -k instructions
uv run --group dev pytest -q tests/test_nothing_local.py
```

The `checks.md` sections named in R16 to R29 each exit 0. They use only `test -f` and `grep`, so `precheck` runs them unattended.

These checks are only the person's, in a live session with the factory enabled:
- Read `orienting.md` whole: does the prose say what the intent asks, beyond the anchor phrases the checks grep for?
- Record a ranked, multi-line instruction through `/sdlc-factory:build`, run `/compact`, and check that the session gets the pointer and the open lines and then gives the three-part update.
- Open the board and check that ranked lines come first, with their rank and line breaks.
- If a factory agent is summarized mid-session, check that it never gets the pointer.

