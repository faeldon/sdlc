---
id: 511
slug: checks-know-their-base
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 511 — Acceptance checks compare against the change's own base, even when stacked in a train · plan

> Written by the builder after reading `cmd_accept()`, `acceptance()`, the factory's
> `_accept_attempt()`, `landing.land_parts()`/`land_signals()`/the batch details, the approve
> prompt's assembly in `factory.py`, and the train's `on`/`stacking` bookkeeping in `train.py`.

## Files to change

- `scripts/sdlc.py`: `acceptance()` gains `warnings` (one constant regex, `MERGE_BASE_RE`, and one
  warning text); `cmd_accept()` takes `base`, works out one `SDLC_BASE` per run (`_accept_base()`,
  new, beside it: `--base` resolved with `rev-parse --verify -q <v>^{commit}` and checked with
  `merge-base --is-ancestor`, else `merge-base <trunk> HEAD`, trunk from `load_config()`'s
  `git.base` of the main checkout), sets or clears it in each check's `host_env()`, and adds
  `base` and `warnings` to its JSON; `cli_accept` gains `--base`. Reuses `_git()`, `host_env()`,
  `main_root()`, `load_config()`.
- `plugins/factory/scripts/factory.py`: `accept_base(root, folder)` (new, beside
  `_accept_attempt()`), read through `train.train_names()`; `_accept_attempt()` appends
  `--base <on>` when it gives one; the approve task adds a `checks-base` prompt part when
  `check_warnings()` (new) reads warnings from `sdlc.py checks` through `_sdlc()`;
  `PROMPT_PARTS["approve"]` names the part.
- `plugins/factory/prompts/approve.md`: the `## checks-base` part.
- `plugins/factory/scripts/landing.py`: `land_parts()` gives each check its `warning`
  (`warnings_by_check()`, matching `checks.md: ## <name>: ` to the longest name); `land_shown()`,
  the batch's list of each check's command under `Acceptance checks` (the long question's
  `details` lists no commands), shows it on the line after the command; `land_signals()` adds
  each warning to the `checks` kind.
- `plugins/factory/README.md`: the landing's question and the stacked rerun say what's new.
- `plugins/factory/agents/builder.md`: prose after the `checks.md` template block (R9).
- `docs/REFERENCE.md`: the acceptance checks paragraph (R10).
- `skills/ship/SKILL.md`: Step 1 shows the `checks` part's `warnings` (R11), prose only.
- `tests/test_acceptance.py`: R1, R2, R3, R6 tests; the two exact-shape tests updated for `base`
  and `warnings`.
- `tests/test_train.py`: R4's `accept_base()` unit test (five cases); R5's two end-to-end runs.
- `tests/test_land.py`: R7's test; the exact-shape `land_parts` asserts gain `"warning": None`.
- `tests/test_prompts.py` + `tests/prompts/approve-checks-base.txt` (new): R8's golden case.
- `.sdlc/work/511-checks-know-their-base/checks.md` (new): R9, R10, R11.

## Work order

1. **`SDLC_BASE` from `sdlc.py accept`** (R1, R2, R3): tests first in `test_acceptance.py`, then
   `_accept_base()` and the env, `base` in the JSON, `--base` on the CLI.
2. **The warning** (R6): `acceptance()`'s `warnings`; through `checks`, `accept`, `preflight`;
   `vet` untouched.
3. **The train gives its `on`** (R4, R5): `accept_base()` and `_accept_attempt()`'s `--base`;
   unit test, then the two train runs.
4. **The landing shows it** (R7): `land_parts()`'s `warning`, the details line, the signal.
5. **The approver is told** (R8): the prompt part, the golden case.
6. **The docs** (R9, R10, R11) and their `checks.md` sections; the docs' lists searched.
7. **The gate** (R12) through `factory.py check 511`.

## Tests

- R1: `test_accept_sets_sdlc_base_to_the_merge_base` (`tests/test_acceptance.py`).
- R2: `test_accept_with_no_base_unsets_sdlc_base`.
- R3: `test_accept_base_flag_names_an_ancestor_or_is_refused`.
- R4: `test_accept_base_is_the_trains_on_only_while_settled` (`tests/test_train.py`).
- R5: `test_a_check_on_sdlc_base_passes_as_stacked` and
  `test_a_check_on_merge_base_fails_as_stacked` (`tests/test_train.py`).
- R6: `test_merge_base_checks_are_warned_never_refused` (`tests/test_acceptance.py`).
- R7: `test_a_merge_base_check_is_warned_at_the_landing` (`tests/test_land.py`).
- R8: the `approve-checks-base` golden case in `tests/test_prompts.py`; every other
  `approve*.txt` unchanged.
- R9, R10, R11: `checks.md` sections.
- R12: `./check.sh` through `factory.py check 511`.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo, no record changes shape (the
accept record keeps its lines; `base` and `warnings` are only new keys in JSON nothing stores).
A host's `checks.md` that came to name `"$SDLC_BASE"` would, after a revert, see it unset; such a
check should be rewritten before the revert lands.
