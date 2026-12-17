---
id: 431
slug: harness-snapshot-and-built-ins-evaluated-before-adopted
kind: spec
created: 2026-12-17
updated: 2026-12-17
---

# 431 — The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

Assumptions, each checked in the code: the retrospective's figures are built in `scripts/retro.py`, which is bound to `sdlc.py`'s globals, and `cmd_hosts()` already lives there as a command run only by hand. `.sdlc/reports/` ignores itself (`_case_run_dir()` writes its `*` `.gitignore`). `claude plugin list --json` has one reader, `plugin_installs()`. A seed's key lines are free-form (`parse_entries()` keeps any `Key: value` under `fields`). The report's Coverage lines already carry *What changed underneath* (`_underneath_text()`), so a new line there needs no template edit. Nothing in the repo records a real `system`/`init` event with `slash_commands`, `skills` or `agents`, so the probe's reader depends on a recorded fixture (R4, and the questions below).

1. `sdlc.py harness`, run with no flag, writes `.sdlc/reports/harness-<YYYY-MM-DD>.json` in the main checkout (`main_root()`). The file holds `schema` (1), `taken` (the date), `claude` (the version from `claude --version`), `cli` (the subcommands under `claude --help`'s `Commands:` block), `flags` (the long flags under its `Options:` block), `plugins` (each row of `claude plugin list --json` as `name`, `marketplace`, `version` and `enabled` only), `session: null` and `why`. `tests/test_harness.py::test_harness_records_version_commands_flags_and_plugins` fails without it. It runs against a stand-in `claude` that prints a recorded `--help`.
2. A part `harness` can't read is `null`, with its reason under `why` keyed by the part. It is never `[]`: a `--help` whose blocks aren't found gives `cli: null`, not an empty list. With no `claude` on `PATH` the command writes nothing and exits 1 with the reason. Checked by `test_a_part_harness_cant_read_is_null_with_its_reason` and `test_harness_without_claude_writes_nothing`.
3. `harness` without `--probe` never starts a session. The stand-in `claude` records its argv, and `test_harness_runs_no_session_without_probe` fails if any call carries `-p` or `--print`.
4. `harness --probe` adds one `claude -p` call to the run. That call uses `--output-format stream-json --verbose --max-turns 1 --strict-mcp-config`, runs from a fresh empty temporary directory with `host_env()`, and has a timeout. The command reads the first `type: system`, `subtype: init` event and fills `session` with `probed` (the date), `tools`, `commands` (`slash_commands` and `skills` together, without a leading `/`) and `agents`. It keeps built-ins only: a name holding `:`, one starting `mcp__`, and one that matches a user-level command, skill or agent in the Claude config directory (`CLAUDE_CONFIG_DIR`, else `~/.claude`) are all dropped. A key the event lacks is `null` with its reason. `test_the_probe_keeps_only_built_ins` builds it from `tests/fixtures/harness-init.jsonl`, an init event recorded from a real session with its identifiers replaced by neutral values.
5. A snapshot holds no path, host name or account detail. Every key is one R1 or R4 names. The `cwd`, `session_id`, `apiKeySource`, `mcp_servers`, `model`, `plugins` and `uuid` fields of the init event are never read, and neither are `installPath` and `projectPath` of the plugin rows. `test_the_snapshot_holds_no_path_or_account_detail` fails if the written text holds the scratch home's path, the fixture's session id, its `cwd` or its MCP server's name.
6. A second run on the same day replaces that day's file. A run without `--probe` carries over the replaced file's `session` part, so a paid probe is never lost to a free rerun. Checked by `test_a_bare_rerun_keeps_the_days_probe`.
7. A snapshot is never committed. It is written under `.sdlc/reports/`, whose `*` `.gitignore` is created when missing by the same helper `_case_run_dir()` uses. `test_the_snapshot_leaves_the_checkout_clean` runs `harness` in a scratch repo and asserts `git status --porcelain` is empty.
8. `harness` is in neither `READ_ONLY` nor `ALLOW_RULES`, and no skill's `allowed-tools` rule matches it. `check.sh` and no file in `.github/workflows/` names it. `tests/test_skills.py::test_no_skill_or_gate_runs_harness` checks this, using the pattern of `test_no_skill_grants_the_cases`.
9. `sdlc.py retro` gains a `harness` part:
   - With no readable snapshot it is `state: unmeasured` with its `why`.
   - Otherwise it gives `newest` and `before` (dates; `before` is null with one snapshot), `claude` as `from` and `to`, and `appeared` and `disappeared` per kind (`cli`, `flags`, `tools`, `commands`, `agents`).
   - `cli` and `flags` compare the newest snapshot with the one before it. The session kinds compare the newest snapshot that has a `session` with the one before it that has one.
   - A kind that is `null` on either side is listed under `unmeasured`. Its names are never reported as all appeared or all gone.
   - A file that won't parse is skipped, with a problem in `retro`'s `problems`.

   Checked by `tests/test_retro.py::test_retro_diffs_the_two_newest_snapshots`, `test_no_snapshot_is_unmeasured`, `test_a_kind_missing_on_one_side_is_unmeasured_not_appeared` and `test_an_unreadable_snapshot_is_a_problem`.
10. The retrospective reads snapshots as files alone and never runs `claude` for them. `test_the_retro_reads_snapshots_and_runs_no_claude` puts a recording stand-in on `PATH`, builds the `harness` part, and fails on any call.
11. The report's Coverage lines gain one *What Claude Code offers* line, right after *What changed underneath*. It names the version move and the built-ins that appeared or disappeared, by kind. It shows the unmeasured kinds as unmeasured and never names a plugin. `test_the_report_names_built_ins_and_no_plugin` fails if a plugin name from the snapshot appears in `retro --report`.
12. An entry in `docs/FEATURES.md` may carry an overlap marker just before `Specified:`. Its form is ``Overlaps: `<kind>:<name>` (<state>)``, comma-separated, ending with `.`. The kind is one of `cli`, `flag`, `tool`, `command` or `agent`, and the state is one of `unevaluated`, `keep` or `wrap`. One reader, `overlap_markers()` in `retro.py`, parses it. `tests/test_feature_map.py::test_every_overlap_marker_parses` fails on a marker the reader refuses, an unknown kind or state, or a built-in named twice on one entry.
13. In the plugin's own repo (`_own_repo()`), `harness.overlaps` lists each marker with its feature, built-in, state and `present` (true, false, or null when the newest snapshot has no such kind). It also gives `propose: "Evaluate <built-in> against <feature>"` for each `unevaluated` marker whose built-in is present, unless an open register entry has the line `Evaluates: <built-in> against <feature>`. In any other repo, `overlaps` is unmeasured with `OWN_ONLY_WHY`. Checked by `test_an_overlap_present_proposes_one_evaluate_seed`, `test_a_built_in_no_feature_marks_proposes_nothing`, `test_an_absent_or_unmeasured_overlap_proposes_nothing`, `test_an_overlap_already_seeded_is_not_proposed_again` and `test_overlaps_are_unmeasured_in_a_host`.
14. `harness.wraps` lists each `wrap` marker with `present` on this install and `elsewhere: unmeasured`. It never proposes an adopt on its own. Checked by `test_each_wrap_is_listed_with_its_presence`.
15. `skills/retro/SKILL.md` describes the `harness` part in Step 0. Its direction pass files each `propose` as one seed carrying the `Evaluates:` line, never a swap, and shows the wraps. With `state: unmeasured`, Step 7 says to run `sdlc.py harness` (free) or `sdlc.py harness --probe` (one paid call). It grants no rule for `harness` (R8). Check: the `checks.md` section *Retro reads the snapshot*.
16. `guide/process.md` (the retro loop) states the stance once. An overlap is evaluated as an ordinary change, baselining both sides on the same inputs for cost, behaviour and availability. It then ends in one of three ways:
    - Adopt: ours removed and the minimum Claude Code version pinned.
    - Wrap: the built-in where the snapshot shows it present, ours as the fallback, chosen by presence and never by guessing plan or region, with both paths tested, and the marker set to `wrap`.
    - Keep: the marker set to `keep`.

    The retrospective revisits each wrap. Checks: the `checks.md` section *The stance is in the guide*, and `./check.sh`, which fails while `sdlc.py drift` reports anything here (so `.sdlc/setup.json` is re-recorded).
17. `docs/REFERENCE.md` (*Retrospectives*) documents `harness`, `--probe`, the snapshot's path, shape and privacy, the `harness` figure and the marker grammar. `docs/FEATURES.md` gains `harness snapshot` and `overlap marker` entries under *The retro's figures*, and its intro names the marker. Checks: the `checks.md` section *The docs name harness*, and `tests/test_feature_map.py` (every entry's `Specified:` and `Depends on:` resolve).
18. `docs/FEATURES.md` carries the first markers, every one `unevaluated`:
    - `/sdlc:ship`: `command:code-review`, `command:ship`, `command:steward`
    - `ship-security`: `command:security-review`
    - `cost`: `command:simplify`
    - `factory`: `tool:Workflow`
    - `/sdlc-factory:build`: `command:code-review`
    - `worktree`: `flag:--worktree`
    - `/sdlc:close` and `/sdlc-factory:land`: `command:ship`, `command:steward`
    - `/sdlc-factory:autopilot`: `command:schedule`

    Check: the `checks.md` section *The first overlaps are marked*.
19. The command runs on Windows: `shutil.which("claude")`, `encoding="utf-8", errors="replace"` on every `subprocess.run`, `newline="\n"` on the write, and no `shell=True`. The tests of the pure readers (R9's diff, R12's parse, R13 and R14) are marked `portable`. Check: `tests/test_windows.py`, and CI's Windows job.

## Design

**Taking a snapshot: `cmd_harness()` in `scripts/retro.py`.** It sits beside `cmd_hosts()`, as the other command a person runs by hand, and is registered in `sdlc.py` as `harness` with one flag, `--probe`. It resolves `home = sdlc.main_root(root)` and finds `claude` with `shutil.which`. It then fills the parts, each through a small reader that returns `(value, why)`:

- `claude --version`: the first token that `SEMVER_RE` matches.
- `claude --help`: the names under the `Commands:` heading and the `--long` flags under `Options:`, in Commander's two-space-indented layout. If a heading is missing, the part is `null` with "help's <block> not found".
- `claude plugin list --json`: through a new `_plugin_rows(home)` in `sdlc.py`, the raw rows. `plugin_installs()` is rewritten over it unchanged, so the CLI's JSON still has one reader and existing tests pin `plugin_installs()`. Rows are reduced to name, marketplace (split on `@`), version and enabled.
- With `--probe`, `_probe_session()`: the R4 call in a `tempfile.TemporaryDirectory()`. The stream is read line by line until the init event, and the process is then waited out to `HARNESS_PROBE_TIMEOUT` (120 s).

The record is written to `.sdlc/reports/harness-<date>.json` through the `.gitignore` helper that `_case_run_dir()` uses, factored into `_reports_dir(home)`. Before writing, an existing file for the same day is read, and its `session` is kept when this run didn't probe (R6). `claude --version`, `--help` and `plugin list` need no network, and only `--probe` makes a model call.

**Reading snapshots: `harness_figures(home, cfg)` in `retro.py`.** This function is pure apart from reading files: no subprocess. `report_figures()` calls it, and its result is `retro()`'s `harness`. Steps:

1. Glob `.sdlc/reports/harness-*.json` and sort by the date in the name. A file that won't load, or has no `schema: 1`, becomes a problem and is skipped.
2. `newest` is the last file and `before` the one ahead of it. For the session kinds, the same pair is taken among the files with a non-null `session`.
3. For each kind, `appeared` is `now - before` and `disappeared` is `before - now`, both sorted. A null side puts the kind in `unmeasured` (R9). `claude` gives `from` and `to`.
4. In the own repo, `overlap_markers(text)` reads `home / "docs/FEATURES.md"`. Each entry line matches `test_feature_map.py`'s `ENTRY_RE` shape, and an `Overlaps:` clause before `Specified:` gives `(feature, kind, name, state)` rows. `present` is whether `name` is in the newest snapshot's kind, or null when that kind is unmeasured.
5. Open register entries (`sdlc.inbox_entries()`, not `is_building`) with an `Evaluates:` field are matched against `<kind>:<name> against <feature>`, compared exactly after stripping backticks. This is a key line, never a title, as the policy requires.
6. Proposals and wraps follow R13 and R14.

`_harness_text()` renders R11's line, and `_coverage_lines()` appends it after `_underneath_text()`. `templates/retro.md` is unchanged, so `TEMPLATE_READS` and setup's drift are untouched.

**Where the seed's line comes from.** The retro skill writes `Evaluates: <kind>:<name> against <feature>` in each evaluate seed it appends. The script only reads the line, never writes it, as with every seed. When the evaluate change lands, it sets the marker to `keep` or `wrap`, or removes the feature's entry or marker on an adopt. That edit is the decision's record, so the next retrospective stops proposing it.

**Edge cases.**
- With one snapshot, there is nothing to diff (`before: null`), but overlaps and wraps still read presence from it.
- With no session part on any snapshot, every session kind is unmeasured and no overlap of those kinds proposes.
- A marker whose name the install doesn't show is `present: false`. That flags either a plan or region gap or a misspelt marker, and the report shows it either way.
- A host repo gets the diff but never overlaps: an evaluate seed there would ask a host to maintain the plugin.

**Docs.**
- `docs/REFERENCE.md` *Retrospectives*: the command, the snapshot and the figure.
- `docs/FEATURES.md`: the marker grammar, the two entries and the first markers.
- `guide/process.md` *The retro loop*: one paragraph, **What Claude Code adds**, holding the stance. Then `sdlc.py record` runs from the change's own checkout.
- `AGENTS.md` *Retrospectives*: one clause saying `harness` writes only its ignored snapshot and is in neither `READ_ONLY` nor `ALLOW_RULES`, like `hosts`. Ship's context pass weighs that one.

**Boundaries.**
- Always: write only the day's snapshot under `.sdlc/reports/`, and read snapshots as files.
- Asks first: the paid probe, which runs only when the person runs `harness --probe` themselves, at the harness's own prompt.
- Never: run `harness` from the retrospective, a skill, the gate or CI; commit a snapshot; put a plugin, path or account detail in the report; or propose a swap rather than an evaluation.

## Contracts touched

- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). The snapshot is never committed. The committed report names Claude Code's public built-in names alone, never a plugin row (R5, R11). Test data is neutral, and the recorded init fixture has its ids and paths replaced.
- **The retrospective is read-only but for its report, and marks what no record shows `unmeasured`.** `harness_figures()` reads files and runs nothing (R10). No snapshot means `unmeasured`, and a kind missing on one side means `unmeasured` rather than `unused` or `appeared` (R9).
- **No paid run in `check.sh` or CI, and a command that reaches the network or costs money is never in `READ_ONLY` or `ALLOW_RULES`.** `harness` writes a file, so it stays out of both whatever it reaches (R8). The suite uses only stand-ins, and R3 pins that the bare command never starts a session.
- **Writes before a WAIT.** No skill runs `harness`, so it adds no ninth exception. The person runs it by hand, like `hosts`. The retro skill's own writes stay behind its one WAIT, and the evaluate seeds are among the seeds that WAIT approves.
- **`claude plugin list` has one reader (`plugin_installs()`).** That stays true: `_plugin_rows()` becomes the reader and `plugin_installs()` filters it.
- **The register.** `sdlc.py` only reads entries. The `Evaluates:` line is a key line the skill writes in a seed the retro WAIT approves, matched as a key, never by title (`ref_matches()`'s rule).
- **This repo's process docs hold only its answers / `guide/` edits rerun `record`.** The stance goes into `guide/process.md`, since any repo's retrospective reads it. `.sdlc/SDLC.md` is untouched, and `.sdlc/setup.json` is re-recorded (R16).
- **The scripts run on Windows** (R19).
- **The map is checked against the code** (`tests/test_feature_map.py`). The marker sits before `Specified:`, so `SPECIFIED_RE` and the end-anchored `DEPENDS_RE` still read every entry, and the new entries resolve.

No invariant needs to change.

## Alternatives rejected

- **The retrospective takes the free part of the snapshot itself.** That makes `retro` run `claude` and leave a file behind its own back, so the snapshot would be taken whenever a retro runs rather than when the person chose. It would also blur the rule that the retro only reads.
- **Asking first when `harness` runs bare.** A script run by hand has no WAIT and can't ask in a session. A flag is the person's ask, made in the command line itself, and a bare run is always free.
- **Guessing availability from plan, provider or region.** The intent forbids it, and nothing on disk says those reliably. Presence in this install's own snapshot is the only signal.
- **Matching overlaps by judgement, or by a name list kept in `retro.py`.** A judgement is what the open question wanted to avoid, and a list in the code would drift from the map that defines the features. The marker in `docs/FEATURES.md` sits on the feature's own line, where an adopt or keep is recorded.
- **Finding already-seeded overlaps by the seed's title.** Policy forbids matching an entry by title alone. The `Evaluates:` key line is exact.
- **Proposing overlaps in every host repo.** A host doesn't maintain the plugin, so a seed there asking it to evaluate `/code-review` against sdlc's ship would be noise in its register.
- **A new `scripts/harness.py` module.** Another loaded-by-path module, with its own entry in `AGENTS.md`'s map and `tests/test_modules.py`, for a command and a reader that `retro.py` already has the binding and the `hosts` precedent for.
- **Naming snapshots `harness-<date>-<n>.json`.** This keeps every run of a day, but the intent names one file a day. R6 keeps the only thing a rerun could lose that cost money.
- **Turning a wrap into an adopt from the snapshots.** One machine's snapshots can't show every host's install, so R14 lists presence here and marks elsewhere `unmeasured`. The adopt stays the person's call.

## Verification

- `./check.sh`: ruff, the format check, pytest (the new `tests/test_harness.py`, the additions to `tests/test_retro.py`, `tests/test_feature_map.py` and `tests/test_skills.py`) and `claude plugin validate --strict` all pass. pytest reports zero failures and a nonzero count collected, and the drift test is green after `sdlc.py record`.
- `uv run --group dev pytest -q -m portable`: the pure readers' tests pass on Windows (CI).
- `uv run --quiet --script scripts/sdlc.py harness`: exits 0 and writes `.sdlc/reports/harness-<today>.json` with `claude`, `cli`, `flags` and `plugins` filled and `session: null`. `git status --porcelain` stays empty.
- `uv run --quiet --script scripts/sdlc.py retro | jq .harness`: with one snapshot, `before: null`, and `overlaps` lists the R18 markers with `present` null for the session kinds.
- `uv run --quiet --script scripts/sdlc.py drift`: reports nothing.
- `checks.md` (run by `sdlc.py accept`): *Retro reads the snapshot*, *The stance is in the guide*, *The docs name harness* and *The first overlaps are marked*, each an `sh` block of `grep -q` lines that exits 0.
- **The person's:** `uv run --quiet --script scripts/sdlc.py harness --probe`, one paid model call. Healthy output is a `session` with non-empty `tools`, `commands` and `agents`, none holding `:` or `mcp__`, and no path or session id in the file. Compare R18's marker names with `commands` and `tools`, and fix any spelling that differs before the first retrospective reads them. Then run `retro --report` and read the *What Claude Code offers* line.

