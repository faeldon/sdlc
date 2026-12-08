---
id: 313
slug: host-skill-cases
kind: plan
created: 2026-12-08
updated: 2026-12-08
---

# 313 — A host declares its own skills' cases, and ship and the landing run them · plan

> Written by the builder after reading `_cases_report()`, `cmd_run_cases()`, `cmd_ship()`'s
> cases refusal, `SHIP_BRANCHES`, `_config_at()`, retro's `OWN_REPO_*` surface and the
> landing's `_cases_part()`, `land_question()`, `land_signals()` and `_land_readiness()`.

## Files to change

- `scripts/sdlc.py`:
  - `CONFIG_KEYS["cases"]` (`scope`, `run`, both `None`); `load_config()` warns on a half-set
    table; `cmd_config()` prints `cases`.
  - `CASE_SCOPE_TIMEOUT = 60`; `_host_cases(home, trunk)` reads both keys from `_config_at()`,
    a half-set or unreadable table is `None`; `has_cases(home)` (own repo with `evals/`, or
    `_host_cases()`).
  - `_host_scope(checkout, merge_base, command)`: runs `scope` through `_sh()`, parses and
    validates, or `{"unread": why}`.
  - `_cases_report()`: own-repo path untouched but for `cap_usd` (from `CASE_CAP["change"]`)
    when a change is given; then the host path (`source: "host"`; with a change, `skills`,
    `scope`, `cases`, `cap_usd` or `unread`); else `{"available": False}`.
  - `cases_note_lists(line)`: the `Skill evals:` line's parse (moved from factory's
    `read_cases_note()` shape), pinned to it.
  - `cmd_run_cases()`: a host branch (`_run_host_cases()`): `--full` skip, unread skip, empty
    skip, `scope.json` then `run` with `{base}`/`{out}`, read the last line, map the exit.
  - `cmd_ship()`'s refusal and `SHIP_BRANCHES["cases.md"]` widen to `scope or unread`.
  - `_release_cases(home)`: release's cases advice, None in a host (its report has no full
    runs); `cmd_cases()` asks `claude --version` only for the plugin's own suite.
  - `READ_ONLY`'s comment: `preflight` runs a host's `scope`.
- `scripts/retro.py`: `prose_metrics()` and `_inventory()` use `sdlc.has_cases(home)` for the
  cases surface in place of `_own_repo()`.
- `plugins/factory/scripts/landing.py`: `_cases_due(pre)`; `_cases_part()` takes `cap_usd` from
  preflight's part; `land_question()` sums caps; `land_signals()` and `_land_readiness()` use
  `_cases_due()`; `_case_failures()` already reads a `scope.json` with no verdicts as `{}` — a
  test pins it (R17); `land_check`'s part is built when the cases are due, not only when scope
  is non-empty.
- `plugins/factory/scripts/landing.py` (round 2): `_case_record()` reads a run's `scope.json`
  once for `_case_failures()` and `_case_inconclusive()`; `_cases_part()` carries
  `inconclusive`, shown, signalled and approved as shown like a failed case.
- `plugins/factory/skills/land/SKILL.md` and `skills/ship/SKILL.md` (round 2): an `unread` scope
  is due before the question, and `cases` is from either suite.
- `plugins/factory/README.md`: *land-check* says a host's `scope` runs inside `sdlc.py
  preflight`.
- `skills/ship/cases.md`: `cap_usd` in place of $5; either suite; inconclusive is a finding.
- `docs/REFERENCE.md`: `[cases]` in the config block and its contract.
- `AGENTS.md`: *The skills' cases* paragraph, and the host command `preflight` now runs.
- `.sdlc/setup.json`: rerecorded (`sdlc.py record`). Departs from the spec, which said no
  record was needed: `drift` counts config keys, so the two new keys fail
  `test_this_repos_setup_record_is_current` until it is.
- Tests (as built): `tests/test_config_resolution.py` (R1, R2); `tests/test_host_cases.py`
  (new) for R2–R15 and R19, apart from `tests/test_evals.py` because it runs a fake host
  script through `sh`, which the `portable` mark on `test_evals.py` would send to CI's Windows
  job; `tests/test_land.py` (R16, R17); `tests/test_surface.py` (R18), and
  `tests/test_retro.py`'s plugin-repo stand-in, which now also needs an `evals/` folder, as
  `has_cases()` does.

## Work order

1. Config: `CONFIG_KEYS["cases"]`, half-set warning, `config` prints it (R1, R2).
2. The report's host path: `_host_cases()`, `_host_scope()`, `_cases_report()`, `has_cases()`;
   no-change paths don't run scope; own repo untouched plus `cap_usd` (R3–R9).
3. Ship: `SHIP_BRANCHES` and `cmd_ship()` widened (R10).
4. `run-cases` host path, `cases_note_lists()` and its pin (R11–R14), spy test (R15).
5. The landing (R16, R17).
6. Retro surface (R18).
7. Docs and their test (R19).

## Tests

- R1, R2: `test_config_resolution.py`: `[cases]` read with no warning, a non-string warns, a
  half-set table warns and `_cases_report()` reads it unset.
- R3: a host with no `[cases]`: `_cases_report()`/`cmd_preflight()` start no subprocess but
  git (a spy on `subprocess.run`: reading the base branch's config is itself a git call, so
  "no subprocess" is read as no host command), run-cases' skip unchanged.
- R4: `[cases]` added on the change's branch alone → `available: false`; edited on the branch →
  the base's command runs.
- R5: own repo + `[cases]` on base → `evals/` path, scope not run, `cases` from `case_tags()`.
- R6: fake `scope` records its argv and cwd: merge-base sha, checkout, fields.
- R7: `cases` with no id, `cases_nudge()`, release's report: scope never runs.
- R8: parametrised bad scopes → `unread`, preflight's exit and problems unchanged.
- R9: `cap_usd` in both repos' cases part.
- R10: `test_findings.py`: host with scope / unread scope refuses without the note, gets the
  branch; empty scope gets no branch.
- R11–R14: fake `run` per table row; placeholders; `scope.json` before `run`; note parsing and
  the appended `run:`; `--full` skip; pin `cases_note_lists()` to factory's `read_cases_note()`.
- R15: spy: `preflight`, `status`, `config`, `ship` never start `run`.
- R16, R17: `test_land.py`: $2 cap shown; $2+$3 → $5; unread → `cases` before; `by=auto`
  refused; `_case_failures()` on a verdict-less `scope.json`.
- R18: `test_surface.py`: a `[cases]` host lists `cases`, `run-cases`, `cases.md`.
- R19: REFERENCE.md's block has `scope =`/`run =` under `[cases]`; `cases.md` names no dollar
  figure; `test_every_key_has_a_reader` passes.

## Rollback

`git revert` of the change's commit undoes it all. Nothing is written outside the repo but
`run-cases`' folders under `.sdlc/reports/`, which ignores itself; a host's `[cases]` table
would warn `unknown section` again after a revert, as it does today.
