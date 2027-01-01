---
id: 839
slug: gate-records-hide-what-they-should
tier: 1
impact: patch
stage: shipped
created: 2027-01-02
opened: 2027-01-01T16:17Z
updated: 2027-01-02
shipped: 2027-01-02
idea: 2027-01-02-1
depends_on:
serves: [O6]
origin: host
fixes: [2027-01-02-1]
---

# 839 — Gate and acceptance-check records hide credentials and the text a repo says never to commit

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A repo can list text it must never commit, in `[evidence] redact`. The factory hides each match, and
anything that looks like a credential, in the records of what its agents ran. It doesn't do so in
three other records that are committed with a change:

- the gate's (`build/round-<N>.gate.md`, and the landing's and a patch round's);
- the acceptance checks' (`build/land-accept.md`);
- the gate run by hand (`build/gate.md`).

Each holds the last 80 lines a command printed, whether it passed or failed. In scratch repos, a gate
and an acceptance check that each printed a listed pattern and a made-up credential left both in the
record, every time. The check meant to catch such lines before a landing, `forbidden_lines()`,
reported nothing. Close removes the folder from the base branch, but git history keeps the text.

The credential rule also has two faults that matter more once it reads test output:

- `assert token == 'abc'` becomes `assert token =<redacted> 'abc'`, which leaves the value showing.
- `tests/test_x.py::TestSecret::test_y` loses its test name, because `TestSecret:` reads as a secret's
  name.

## Outcome

- No new gate, build, acceptance-check or hand-gate record holds a credential the rule knows, or a
  match of the base branch's `[evidence] redact`. That covers the output, a remote gate's `Fallback:`
  reason, and the lines a busy gate leaves when it parks.
- A secret that runs over several lines is hidden whole, even where the 80-line cut falls inside it.
- A failing test's name survives in the record, unless its own parameters hold a secret.
- A landing that finds such text in a record written before this change stops and names the file and
  line, never the text. `factory.py defuse` cleans it, and the record still counts as the script's.
- **Moves O6:** a factory run can't put into history what its repo said never to commit.

## Adds or removes

It adds no setting, command or record. The credential rule moves from the factory's `evidence.py` to
`scripts/run_records.py`, which both scripts already load, so there is one copy and the hand gate can
use it. Committing no output at all would also fix this, but the builder, the board and a landing's
bisect read those lines.

## Affected

- **Area:** the records a change commits, in the factory and in the core.
- **Files & components:** `scripts/run_records.py`, `scripts/sdlc.py` (`cmd_gate()`),
  `plugins/factory/scripts/factory.py` (the gate, `_accept_attempt()`, `forbidden_lines()`,
  `cmd_defuse()`, `_evidence_table()`), `plugins/factory/scripts/evidence.py`,
  `plugins/factory/scripts/parking.py`, `tests/failed_gate.py`, their tests,
  `plugins/factory/README.md`, `docs/REFERENCE.md`.
- **Downstream:** every host. Gates and checks run and are judged as before; only what the record
  keeps changes. A change already open during the upgrade may need one `defuse` before it lands.
- **Contracts:** a record counts only while the ledger vouches for it. The pure modules run no
  subprocess. `sdlc.py` never imports the factory.

## Constraints

- Hide before the output is cut to its last lines and before the record is vouched for.
- Only text a command printed is cleaned. The record's own lines (`Verdict:`, `Build:`, a check's
  name and its exit) keep their shape, since scripts read them back.
- What a command answers is still judged from its real output: the exit, a busy answer, the verdict.
- Cleaning twice gives the same text as cleaning once, so a cleaned record is never refused again.
- `[evidence] redact` is read from the base branch in both scripts. A bad pattern is left out, and
  never stops a run.
- No message, test or doc quotes a hidden value or a real credential.
- Agents' replies keep today's rule: the repo's patterns, not the credential shapes. A review that
  says `password: str` would otherwise lose its words.

## Open questions

None.

## Approach

1. **One cleaner, in `run_records.py`.** Move `REDACTED`, `SECRET_NAME`, `SECRET_SHAPES` and the
   function that applies them there, with the part of `_evidence_table()` that checks and compiles
   the patterns. `evidence.py` and `factory.py` use those. Correct the name shape: `==` is read whole,
   so the value after it is hidden, and `::` is never a separator.
2. **Use it on everything a command printed.** In the factory: the gate's output, `Fallback:`'s
   reason, each acceptance check's output and problem lines, and a busy gate's resource, holder and
   time. In the core: the hand gate's output, with the patterns read from the base branch's
   `.sdlc/factory.toml`, as `_machine_at()` reads `[machine]`, whether or not the factory is enabled.
3. **Catch and clean older records.** `forbidden_lines()` also reads the output in those records, and
   counts a line only when cleaning would change it. `defuse` cleans that output one attempt at a time,
   leaves the record's own lines alone, and vouches for the result only when the record was vouched for
   before. Where an attempt's output starts inside a private key, everything up to the key's end is
   hidden. Files a person wrote, such as the intent, are not searched for these: rewriting a person's
   words is another decision.
4. **Keep a landing's bisect honest.** `tests/failed_gate.py` reads failing test names from a red
   record, and a run where none of them exists counts as a pass. A half-hidden name would make the
   wrong change look at fault, so a name holding `<redacted>` names nothing and the whole check runs.
   The README says the same for a host's own `bisect_check`.
5. **Tests.** For each record, on a pass and on a fail: a pattern and a fake credential are absent,
   and the record is still vouched for and read back the same. A key longer than the cut is hidden.
   The two corrected shapes. Cleaning twice. A change's own `factory.toml` is ignored. An older record
   is refused, then cleaned, then accepted. The bisect runs the whole check on a hidden name. One test
   lists the places that write command output into a change's folder, so a new one can't skip the
   cleaner.
6. **Docs.** What `[evidence] redact` covers, in the factory README and in REFERENCE.md's part on the
   hand gate.
