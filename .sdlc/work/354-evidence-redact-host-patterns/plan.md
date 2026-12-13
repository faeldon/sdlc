# 354 — Plan

> The build's plan, written after reading the code: what changes, in what order, and what each
> test proves. Tier 1: the intent's Approach is the spec; this plan covers more than two files.

## Files to change

- `plugins/factory/scripts/factory.py`
  - `DEFAULTS["evidence"] = {"redact": []}`, so `[evidence]` is a known key.
  - `_evidence_table(table)`: validates `[evidence] redact` (a list of strings, each a regular
    expression that doesn't match the empty string), a warning naming each bad pattern, which is
    left out; the good ones kept. `_evidence(root)` reads it from `_base_factory(root)` alone, as
    `_land()`, `_ui()` and `_gate_jobs()` do.
  - `evidence_redact(root)`: the compiled patterns, the one reader `evidence.py` asks.
  - `_load_config()`: `cfg["evidence"]`, its warnings, and a warning when this checkout's own
    `[evidence]` differs from the base branch's, as `[park]`/`[ui]` get.
  - `replaced_digest(target, root)`: the citations redacted by the host's patterns before the
    digest, so `_cloned()`'s comparison keys match.
- `plugins/factory/scripts/evidence.py`
  - `_redacted(text, shapes=())`: `SECRET_SHAPES`, then each host shape, as `REDACTED`.
  - `redacted_calls(calls, shapes=())`: the same shapes on command, output, why.
  - `write_evidence_record()`: `redacted_calls(calls, factory.evidence_redact(root))`.
  - `evidence_problems()`: each citation through `_redacted(c, shapes)` with the same shapes,
    once, before any key is taken, and the record's own calls through `redacted_calls(…, shapes)`
    too (round 1), so a record written before a pattern was set still matches, so the record and the match never disagree (`_command_key()`
    re-applies only `SECRET_SHAPES`, which is idempotent on redacted text).
  - Docstring: the record's section on what it never holds names the host's patterns.
- `tests/test_modules.py`: `EVIDENCE_REACHES` gains `evidence_redact`, the one `factory` name the
  writer and the judge both ask (added in the build: the module-boundary test pins the set).
- `plugins/factory/README.md`, *Configuration*: the `[evidence]` table and its base-branch rule.
- `docs/REFERENCE.md` lists no `factory.toml` keys but `[park]`'s (core reads it): no change.

Reused: `_base_factory()` (base branch only), the `load_config()` warning pattern, `REDACTED`.

## Work order

1. Config slice: `DEFAULTS`, `_evidence_table()`, `_evidence()`, `evidence_redact()`, the
   `load_config()` lines. Tests: unset is empty; a base-branch list compiles; a bad pattern and an
   empty-matching one warn naming it and are left out; a change's own `[evidence]` is ignored and
   warned about.
2. Record slice: `_redacted()`/`redacted_calls()` shapes, `write_evidence_record()`. Test: an
   `agent` run whose session ran a command and printed output matching the base branch's pattern
   writes a record holding neither match; unset leaves the record as today.
3. Judge slice: `evidence_problems()` and `replaced_digest()`. Test: the reply citing the command
   unredacted has no problems; the digest of a reply with the host pattern equals the judge's.
4. Docs: README configuration table and prose; evidence.py docstring.

## Tests

- `tests/test_evidence_record.py`:
  - `test_a_host_pattern_is_redacted_from_the_record`: record holds no match in command or
    output; the reply citing the command unredacted passes `evidence_problems()`.
  - `test_no_host_pattern_leaves_the_record_as_it_was`: unset changes nothing.
- `tests/test_factory_loop.py` (beside `test_config_defaults_and_its_warnings`, which now expects
  `evidence`): `test_the_host_patterns_are_the_base_branchs`: bad pattern warned and left out; a
  change's own setting ignored and warned. It lives here, not in `test_evidence_record.py`, so that
  file doesn't reach `_base()` and join `_resolve_trunk`'s selection, which
  `test_the_selection_on_this_repo_is_bounded` caps at 38.
  - the digest: `replaced_digest()` with the host's shapes equals `citations_digest()` of the
    judged citations.

## Rollback

`git revert` undoes it all: no data written but the records it redacts from then on, which stay
valid (vouched as written).
