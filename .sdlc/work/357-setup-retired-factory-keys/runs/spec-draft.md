---
id: 357
slug: setup-retired-factory-keys
kind: spec
created: 2026-12-13
updated: 2026-12-13
---

# 357 — Setup proposes removing a factory key the plugin has retired · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Assumptions checked in the code. `drift()` (`scripts/sdlc.py`) reads only `.sdlc/config.toml`, from the checkout it runs in, and `RETIRED_KEYS` is empty today. The factory warns about `gate_jobs` in `_machine()` (`plugins/factory/scripts/factory.py`) with a fixed string that names neither the file nor the line. The only pin on that string is `test_gate_jobs_is_deprecated_but_still_read`, which checks for `gate_jobs is deprecated` and `[machine] slots`. `.sdlc/deprecations.toml` removes the `gate-jobs` shim in `1.16.0`, and the plugin is at `1.14.1`. Core already reads the base branch's `factory.toml` by `git show refs/heads/<trunk>:` in `_machine_at()`, so core reading that file is already allowed.

R1. `factory.py` holds `DEPRECATED_KEYS`, a dict of top-level keys. Each entry has `now` (what replaces the key), `until` (the release that stops reading it) and `default` (the value that makes the line a no-op). `gate_jobs` is the one entry: `{"now": "[machine] slots", "until": "1.16.0", "default": 1}`. Core holds its own copy, `FACTORY_KEYS`, in `sdlc.py`, and never imports `factory.py`. `test_factory_keys_match_the_factorys` (`tests/test_machine.py`) checks three things and fails otherwise:
- every entry in the factory's list has an identical entry in core's;
- core has an extra entry only when its `until` is not newer than the running plugin's version;
- `gate_jobs`'s `until` equals the `gate-jobs` shim's `remove_in` in `.sdlc/deprecations.toml`.

R2. The base branch's `.sdlc/factory.toml` may set a key from `FACTORY_KEYS` while the running plugin is older than the key's `until`. Then `drift()` adds one `report` entry for it, which carries:
- `what: "factory"`, `class: "deprecated"`, `where: ".sdlc/factory.toml: <key>"`;
- `line` (its 1-based number in the base branch's text) and `text` (that line, as written);
- `now`, `until`, a `detail` naming the release that stops reading it, and a `fix`.

When the value equals `default`, the `fix` says removing the line changes nothing; otherwise it names `now`. `test_a_deprecated_factory_key_is_reported` (`tests/test_setup_lifecycle.py`) puts `gate_jobs = 3` on the base branch and checks all of these. It also checks that `readiness`'s `complete` is false while the entry stands.

R3. If the running plugin is at or past the key's `until`, the same entry goes in `breaking` instead, with no `class`, and its `detail` says the plugin no longer reads the key. `test_a_retired_factory_key_is_breaking` stands in a plugin version of `1.16.0` and asserts the entry is in `breaking` and not in `report`.

R4. In each of these cases the factory read adds nothing to `drift()`, and its output is exactly what it is today:
- no `.sdlc/factory.toml` on the base branch;
- a file that sets no listed key;
- a file that won't parse;
- no base branch at all.

`test_no_factory_key_reports_nothing` covers each case.

R5. Whether a key is set is read from the base branch's committed file. It is never read from the checkout's file when the checkout is on another branch:
- a change's worktree whose own `factory.toml` sets `gate_jobs`, over a base branch that doesn't, reports nothing;
- a base branch that sets it, under a worktree whose file doesn't, still reports it.

`test_a_changes_factory_toml_is_never_read_for_the_base_branchs` covers both.

R6. An entry carries `path: ".sdlc/factory.toml"` and `proposed` only when both hold:
- the checkout `drift` runs in is on the base branch;
- its working file sets the key on a top-level line.

A top-level line is one before the first table header, of the form `<key> = <value>`, optionally indented and optionally followed by a `#` comment. `proposed` is that file's text with that one line removed. Every other line stays byte for byte, comments and blank lines included. Otherwise the entry has no `proposed`, and its `fix` says what to do instead: remove the key by hand (it isn't a plain top-level line), or run `/sdlc:setup` from the main checkout. `test_setup_proposes_removing_only_the_keys_line` checks that `proposed` is the text minus exactly that line, on a file that has a comment above the key, a trailing comment on it and a `[machine]` table below it. It also checks there is no `proposed` from a worktree, and none for a key written as `"gate_jobs" = 3`.

R7. Suppose the checkout is on the base branch, its working file no longer sets the key, and the committed file still does. That is a removal waiting to be committed, so `drift()` reports no entry for the key. `setup_uncommitted()` then lists `.sdlc/factory.toml`. It does so only when the working file is the committed text with exactly listed keys' lines removed, and never for any other uncommitted edit to the file. `test_a_removed_factory_key_waits_only_for_its_commit` checks three things:
- no entry is reported;
- `uncommitted` includes the file after the removal;
- `uncommitted` doesn't include it after an unrelated edit.

R8. `skills/setup/drafts.md` drafts a `factory` entry as its `proposed` edit, shown as a diff and approved by Step 4's one question. That makes a `deprecated` entry the one `report` class drafted without being asked. An entry with no `proposed` is shown with its `fix` and no edit. `skills/setup/SKILL.md`'s Step 5 writes the edit as approved. `test_setup_drafts_a_factory_key_removal` (`tests/test_skills.py`) checks that `drafts.md` names `factory.toml`, the `deprecated` class and `proposed`. The existing `tests/test_skills.py` checks still pass: one WAIT, and every bash command has a rule. No new command is added.

R9. While the base branch's `factory.toml` sets `gate_jobs`, the factory's warning names:
- the file and the base branch (`.sdlc/factory.toml on <base>`);
- the line number and the line as written;
- what replaces the key, or that removing it changes nothing when the value is the default;
- the release that stops reading it.

It keeps the words `gate_jobs is deprecated` and `[machine] slots`. `test_gate_jobs_warning_names_the_file_and_line` (`tests/test_machine.py`) checks the warning on a base branch with `gate_jobs = 3` on line 2. `test_gate_jobs_is_deprecated_but_still_read` still passes.

R10. The factory's `key_line(text, key)` and core's copy return the same answer on one table of inputs, each answer a line number or `None`:
- a plain top-level key;
- an indented key;
- a key with a trailing comment;
- a key under a table;
- a quoted key;
- a key that appears only inside a comment;
- an empty text.

`test_key_line_copies_agree` (`tests/test_machine.py`) checks them.

## Design

**One list, two copies.** `DEPRECATED_KEYS` in `factory.py` belongs to the factory and drives its warning. `FACTORY_KEYS` in `sdlc.py` is core's copy, kept next to `RETIRED_KEYS` and pinned by R1. This follows the pattern core already uses for `CONFIG_FILE` and `GATE_JOBS_DEFAULT` (`tests/test_hand_gate.py`). Whether a key is deprecated or retired comes from the running version against `until`, compared with `_older()`, which drift already uses. So the 1.16.0 release needs no edit here to switch `gate_jobs` from `report` to `breaking`. When the shim comes out, `gate_jobs` leaves the factory's list but stays in core's. R1 allows that, because its `until` has passed. That is how a host on 1.16.0 or later still gets told, instead of the setting just going unread.

**Reading the file.** A new `_factory_drift(root, trunk)` in `sdlc.py` is called from `drift()` after the config block. It gets the trunk from `load_config()`'s resolved `git.base`, which drift already calls, and returns entries for `report` and for `breaking`. It works in four steps:
1. Read the base branch's text with `_git(main_root(root), "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}")`, the same read `_machine_at()` does.
2. Parse it with `tomllib` only to learn which listed keys are set at the top level, and their values.
3. Find each key's line with `key_line()`, a line scan that never round-trips TOML.
4. Read the checkout's branch with `git symbolic-ref --short HEAD`. It decides whether a working file can be proposed against (R6) and whether a removal is waiting to be committed (R7).

A missing trunk, a missing file or a file that won't parse returns nothing (R4). `factory.toml` errors are the factory's to report, through `factory.py config`.

**Why `report` for a deprecated key and `breaking` for a retired one.** `breaking` is defined as "what the plugin would now misread" (`drift()`'s docstring and REFERENCE.md). A deprecated key is still read, so it isn't breaking, but a person should still see it. Like an unknown config key, it keeps `complete` false through `drift_pending()`, so `status`'s setup nudge appears after an update. A deprecated entry carries a `fix`, so `record` never clears it (the `RECORD_CLEARS` rule in `tests/test_defaults.py`). It goes away only when the line is gone.

**The edit.** Setup's `Edit` removes one line from the file in its own checkout, and only when `drift` offered a `proposed`. That only happens on the base branch, so the person's commit lands where the factory reads it. Setup never writes another checkout's file. From a worktree, the `fix` says to run setup from the main checkout. Setup's Step 6 commit names `.sdlc/factory.toml` through `setup_uncommitted()` (R7). R7's exact-removal test keeps an unrelated edit someone left in that file out of setup's commit.

**The factory warning.** `_machine()` builds its message from `DEPRECATED_KEYS["gate_jobs"]`, the base branch's text and `key_line()`. The text comes from `_git(root, "show", f"{base}:{CONFIG_FILE}")`, which `git_memo()` keeps for the call. For example: `gate_jobs is deprecated (.sdlc/factory.toml on main, line 2: gate_jobs = 3): [machine] slots sets the machine's budget, and a gate's weight in it is the plugin's; gate_jobs still bounds the gates at once until 1.16.0 stops reading it`. When the value is the default, it says `remove the line: 1 is the default`.

**Docs.** `docs/REFERENCE.md`, *After an update*, adds `factory.toml`'s deprecated and retired keys to what `drift` reports and setup drafts. The table gets a `deprecated` row. `plugins/factory/README.md`'s `gate_jobs` line says setup proposes removing it. AGENTS.md's factory paragraph lists the base branch's `factory.toml` among what core reads, now also for setup's drift.

**Boundaries.**
- **Always:** detect on the base branch's committed file, and remove only the key's own line, behind setup's existing question.
- **Ask first:** nothing new. The existing Step 4 question covers the edit.
- **Never:**
  - rewrite or reformat any other part of `factory.toml`;
  - add a key such as `[machine] slots` on the host's behalf;
  - report factory keys that aren't in the list;
  - change how the factory reads `gate_jobs` before its shim's release.

## Contracts touched

- **`factory.py` never imports `sdlc.py`, and core reads the factory's files only through pinned copies** (AGENTS.md, *The factory*). Core gets `FACTORY_KEYS` and `key_line()` as copies, pinned by R1 and R10, and reads `factory.toml` with `git show` as `_machine_at()` does. AGENTS.md's list of what core reads of the factory's files gets the new read. That's an edit to the map's wording, not a change of rule.
- **Settings are read from the base branch, never the change's checkout** (`_base_factory()`, `_machine_at()`, `_config_at()`). Detection reads the base branch's committed file (R5). The working file is read only when the checkout is on the base branch, and only to propose the edit or to see that one is waiting to be committed.
- **Setup: drift's three-way compare, and `breaking` only for what the plugin would now misread** (AGENTS.md, *Setup*). A deprecated key stays out of `breaking`. A retired one is exactly that case. `drift_pending()` is unchanged, so `readiness`'s `complete` and `setup_nudge()` still share one rule.
- **A writing skill has exactly one WAIT and writes nothing before it** (`tests/test_skills.py`). The removal is one more item under Step 4's existing question, with its diff as the preview. Step 0 runs no new command, so `allowed-tools` doesn't change.
- **A shim's entry is removed in the release it names** (`.sdlc/deprecations.toml`, `RETIRED_KEYS`'s comment). Core's `FACTORY_KEYS` entry is a note about a retired key, not a shim. It deliberately outlives the `gate-jobs` shim, the way REFERENCE.md describes `RETIRED_KEYS` keeping a note "until the release that drops the note". Which release drops it is left for the person (see below).
- **The scripts run on Windows.** Paths shown use `as_posix()`. No new `write_text` is added, because the skill's `Edit` writes the file.

## Alternatives rejected

- **Putting factory keys into `RETIRED_KEYS` under a `factory.` prefix.** `RETIRED_KEYS` is keyed by `config.toml` section, and drift walks `config.toml` to match against it. Mixing in a second file's keys would have the config walk call a real `[factory]`-like section retired, and would break `test_retired_keys_point_at_live_keys`.
- **Gating the check on `factory_enabled()`.** That reads each person's own Claude Code settings, so two teammates would get different `drift` and `complete` answers for the same commit. A file the factory reads still matters to a host that has it switched off today and back on tomorrow.
- **Rewriting `factory.toml` through a TOML library.** It drops comments and reorders keys, which the intent rules out. A line scan removes only the key's line.
- **Reading the checkout's `factory.toml`, as drift does for `config.toml`.** A change's worktree could hide or invent a key, and the factory never reads it there.
- **Dropping the factory's warning in favour of setup.** A host that never runs setup would lose the only notice it gets.
- **Proposing `[machine] slots = <n>` as the replacement.** Unset, the pool is the usable cores, which is right for most hosts. Writing a number would pin one machine's core count into a shared file.

## Verification

- `./check.sh`: ruff clean, format clean, every test passing (the new ones included), and `claude plugin validate --strict` passing.
- `uv run --group dev pytest -q tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py -n auto`: all pass.
- By hand, in a scratch host with the factory: commit `gate_jobs = 3` to `.sdlc/factory.toml` on `main`, then run `uv run --quiet --script <path-to-clone>/scripts/sdlc.py drift`. Healthy output has one `report` entry with `class: "deprecated"`, `line`, `text`, `until: "1.16.0"` and a `proposed` missing just that line. `uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py config` warns with the file, `on main`, the line number and `1.16.0`.
- The person runs `/sdlc:setup` in that host. The Step 4 dialog shows the one-line diff. After yes, the file has lost only that line, `drift` has no factory entry, and the suggested commit names `.sdlc/factory.toml`.

