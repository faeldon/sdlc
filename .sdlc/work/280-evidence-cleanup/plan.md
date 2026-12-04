# 280 — Plan

> Tier 1 with an Approach that touches more than a couple of files: the factory script, its tests,
> the factory README and AGENTS.md.

## Files to change

- `plugins/factory/scripts/factory.py`
  - Remove `read_evidence()`, `is_read()`, `_simple_read()` and what only they use (`READS`,
    `SEPARATORS`, `REDIRECTS`, the awk/sed/find helpers, `_substitutes()` if nothing else calls
    it). Keep `EXIT_RE`: `session_calls()` reads an echoed exit with it, and `sdlc.py`'s
    `EVIDENCE_EXIT_RE` is pinned to it.
  - `evidence_problems()`: with no record, or one that isn't `vouched()`, return one problem
    naming the record (missing, or not the script's), plus the failed write's reason from
    `runs/unrecorded` when it holds one for the reply. A reply named in `runs/unrecorded` is a
    problem even when an earlier run's record is there and vouched: the latest run's calls are
    not in it.
  - `_record_evidence()`: on a failure (no stream, `OSError`), append `<reply>: <why>` to
    `runs/unrecorded` (`UNRECORDED`); on a success, drop that reply's lines from it.
  - `SECRET_NAME`: 244's wide match kept (any name holding a secret's word, a suffix after it
    included, so `SECRET_KEY_BASE` and `DB_PASSWORD_PROD` stay redacted), but `token` followed
    by `s` is no secret's word, so `max_tokens`, `num_tokens` and `tokens_used` survive (round 1:
    the first build's "ends in the word" rule let suffixed secrets through). `x-api-key` is
    matched too. `Authorization:` and the value shapes (`ghp_…`, `sk-…`, `AKIA…`, a PEM block)
    are redacted as before.
- `plugins/factory/scripts/landing.py`: the resolver's own records include `runs/unrecorded`, so
  a failed write is named as such, not as a stray edit.
- The fallback's tests' helpers: `tests/factory_helpers.py`, `tests/train_driver.py`, and the
  hand-filed replies in `test_land.py`, `test_train.py`, `test_factory_loop.py`,
  `test_records_ledger.py` (its rows count the gate's records alone).
- Tests that pinned the old rules (`test_factory_depth.py`, `test_evidence_headings.py`,
  `test_land.py`'s `NO_EXIT`, `test_factory_gate.py`'s `is_read`, `test_evidence_record.py`'s
  R9 tests) are removed or rewritten against the record.
- `plugins/factory/README.md`, `AGENTS.md`: drop the fallback's description.

## Work order

1. Redaction narrowed (self-contained): test `max_tokens: 4096` survives, `api_key: sk-…` doesn't.
2. Failed write recorded in `runs/unrecorded` and named by `evidence_problems()`.
3. Fallback removed: a missing / unvouched record is a stop naming it; helpers and old-rule tests
   updated so the suite is green.
4. Docs.

## Tests

In `tests/test_evidence_record.py`:

- `test_redaction_keeps_a_count_of_tokens`: `max_tokens: 4096` survives; `api_key: sk-…`,
  `SECRET_KEY_BASE=…`, `DB_PASSWORD_PROD=…` and other names holding a secret's word don't
  (Outcome 3).
- `test_a_failed_record_files_the_reply_and_is_named`: a failed write goes to `runs/unrecorded`
  and is named, a later written run clears it, and a failed later run is named beside an earlier
  vouched record (Outcome 2).
- `test_without_a_record_the_reply_is_a_stop` (replacing R9's old-rules test) and
  `test_an_edited_record_is_not_read`: no record, a directory at its path, or an edited record
  is one problem naming the record; typed exits are never read (Outcome 1).
- `test_no_old_rules_remain`: `read_evidence`, `is_read` and `READS` are gone.

Tests that filed replies by hand leaned on the fallback. They now give each reply its record:
`factory_helpers.said_calls()` reads the calls a reply says it ran, and `_recorded()` writes them
as a vouched record (`_build_report()`, `_review()`, `train_driver.drive_train()`, test_land's
and test_train's hand-filed replies), and in-process `_claude` stand-ins return those calls as
their stream. The old rules' own tests (`test_evidence_headings.py`, `is_read` and
`read_evidence` cases in `test_factory_depth.py`, `test_land.py`'s 119 and `NO_EXIT` read cases)
are removed.

## Rollback

Nothing outside the repo: `git revert` undoes it. A `runs/unrecorded` file left in an open
change's folder is inert once reverted.
