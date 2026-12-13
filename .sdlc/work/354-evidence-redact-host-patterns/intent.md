---
id: 354
slug: evidence-redact-host-patterns
tier: 1
impact: minor
stage: shipped
created: 2026-12-13
opened: 2026-12-13T01:03Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-13-4
depends_on:
serves: [O3]
origin: self
closes: [351]
fixes: [2026-12-13-4]
---

# 354 — A host can name what evidence records redact, so its own content check never ejects a change for a command the builder ran

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The factory writes every command an agent session ran, with its output's tail, into the change's
`build/*.evidence.md`, and the change commits it. It redacts only credential shapes
(`SECRET_SHAPES` in `plugins/factory/scripts/evidence.py`). A host whose `[commands] check` guards
its tracked text against a pattern (issue #351's host forbids a currency amount in any committed
file) can have that check fail on the record alone: a builder that greps its own fixtures for the
forbidden pattern leaves the pattern in the record's `Command:` line, the landing gate goes red on
a file the change didn't build, and the train ejects the change. The record can't be fixed by
hand: it is in `RECORD_GLOBS`, vouched by the records ledger, so an edited one is refused. The
host's only ways through were to weaken its check or to wait. Bug 2026-12-13-4.

## Outcome

- A host can list regular expressions in the base branch's `.sdlc/factory.toml` (a new key, for
  example `[evidence] redact = ['(?i)\bPHP ?\d']`), and each match is written as `<redacted>` in
  every evidence record the factory writes from then on: in each call's command, its output and its
  why, as the credential shapes are, before the record is vouched for and written.
- The key is read from the base branch's file, never the change's own, so a change can't turn its
  own redaction off. Unset, nothing changes: records are what they are today.
- A citation in a reply's `## Evidence` is matched against the record as the record redacts it, so
  a builder that cites the command it ran, pattern and all, still has its evidence accepted (the
  rule `evidence_problems()` already applies to credentials).
- A pattern that isn't a valid regular expression is refused where the config is read, naming it,
  as other bad factory config is, never skipped in silence and never crashing a run part way.
- The key is documented with the factory's other configuration (`plugins/factory/README.md`,
  *Configuration*) and wherever `docs/REFERENCE.md` lists `.sdlc/factory.toml`'s keys.
- Tests: a record written with a host pattern holds none of its matches in command or output; a
  reply citing the unredacted command still passes `evidence_problems()`; unset changes nothing; a
  bad pattern is refused; a change's own `factory.toml` setting is ignored.

## Approach

Read the new list in `_base_factory()`'s path (compile each pattern once, refusing a bad one), and
pass the compiled patterns to `evidence.py` alongside `SECRET_SHAPES`: `_redacted()` takes the
extra shapes, `redacted_calls()` and the citation side of `evidence_problems()` use the same ones,
so the record and the match never disagree. `evidence.py` stays pure: it is given the patterns,
it doesn't read config. Update `evidence.py`'s docstring section on what a record never holds, the
factory README's configuration table, `docs/REFERENCE.md` if it lists the keys, and add the tests
above in `tests/test_evidence.py` / `tests/test_evidence_record.py`.

## Open questions

- Is the second shape the issue offers (run the host's content check over a record before vouching
  it, and mend the reply then) worth doing too? Proposed: no; redaction alone means the record
  never holds the text, and running a host's check per agent run would be a second host command
  the factory runs.
- Section and key name: `[evidence] redact` or `[factory] evidence_redact`? The builder follows
  how the file's other sections are named.
