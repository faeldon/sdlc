---
id: 481
slug: ansi-c-split-and-gate-jobs-param
tier: 1
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-19T23:07Z
updated: 2026-12-20
shipped: 2026-12-20
idea: [2026-12-20-2, 2026-12-20-3, 2026-12-20-5]
depends_on:
serves: [O3]
origin: self
---

# 481 — A `$'…'` word splits and records as the shell reads it, and the slot functions drop `gate_jobs`

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

477 (closing #474) made a citation key a `$'…'` word by its value, bash's ANSI-C escapes decoded
(`_command_words()`, `_ansi_c()` in `plugins/factory/scripts/evidence.py`). It left two loose ends
in its notes, carried forward as 2026-12-20-2 and 2026-12-20-3:

- `_split()` and `_still_open()` still read a `$'…'` word as a plain `'…'` one. A `\'` inside it
  (`$'it\'s'`) closes their quote early. A call holding one may be split at the wrong place, or
  kept whole as an open quote, and a citation of it read on past its line. The key reads it right;
  the splitting and the line-joining don't.
- A `$'\u2028'`, `$'\x85'` or `$'\x1c'` word, once the harness decodes it, holds a character
  `str.splitlines()` breaks a line at. The evidence record writes each call through `_indented()`
  (`text.splitlines()`) and reads it back the same way, so the call comes out over two lines and
  is read back with a newline in it. A citation of it then matches nothing.

Either one turns an honest `## Evidence` citation into a "never ran" problem, which is a mend
stop (`evidence_problems()`) the person may have to rerun past. Both are rare, but each is a
false stop on a reply that did what it says.

The group also takes 2026-12-20-5, 475's carried note. 475 stopped reading `gate_jobs` from any
`factory.toml`, so the pool's gate count is always 1, but the slot functions still take it as a
parameter: `step_weight()`, `gate_turns()`, `slot_range()`, `slot_pick()`, `take_plan()` and
`_use_text()` in `plugins/factory/scripts/factory.py`, their pinned copies in
`scripts/factory_records.py`, and the `machine` dict's fixed `gate_jobs` key. Pure tests still pass
a turn count (`test_gate_jobs_still_bounds_the_gates_at_once`,
`test_gate_jobs_gates_fit_and_one_more_waits`, `HAND_TWO` in `tests/test_hand_gate.py`). The note
waited on bug 2026-12-19-31, which 476 fixed and landed. A parameter that is always 1 reads as a
knob that isn't there.

## Outcome

- `_split()` and `_still_open()` treat `$'…'` by ANSI-C quoting rules: a `\` inside it escapes the
  next character, so `\'` doesn't close the word. A call such as `echo $'it\'s' && true` splits
  into its two commands, and `_still_open()` reads it as closed.
- A recorded call whose text holds a `splitlines()` break character other than `\n` (U+2028,
  U+2029, U+0085, U+001C–U+001E, `\v`, `\f`, `\r`) is written on its own lines as the shell sees
  them, and read back the same. A citation of it matches the call that ran it.
- Records written before this change read as they did: a record holding none of those characters
  is byte-for-byte what it is today.
- Tests in `tests/test_evidence_record.py`, or the file that holds 477's citation tests, cover each
  case, and each fails on today's code.
- No slot function takes a `gate_jobs` argument, in `factory.py` or in `factory_records.py`'s
  pinned copies, and the `machine` dict holds no `gate_jobs` key. A gate's weight and the gate
  turns are what they are with 1 today. The tests that passed a turn count are removed or rewritten
  to the one-turn pool, and `tests/test_modules.py`'s pins still hold.

## Adds or removes

It patches two readers to the quoting rule the key already follows, and changes the record's
line splitting from `splitlines()` to `\n` alone where calls are written and read. It removes the
`gate_jobs` parameter and key, which nothing sets any more. Nothing
underneath can be removed instead: `_split()` and `_still_open()` must know about quotes, and the
record must split on something.

## Affected

- **Area:** the factory's evidence check (`plugins/factory/scripts/evidence.py`), and the
  machine pool's slot functions (`plugins/factory/scripts/factory.py`, `scripts/factory_records.py`,
  and `scripts/sdlc.py` where the hand gate reads the `machine` dict).
- **Files & components:** `_split()`, `_still_open()` and the quote scanning they share,
  `_indented()` and the record reader around `record_runs()` / the call parser, and their tests;
  the six slot functions, their copies, the `machine` dict and the tests in `tests/test_machine.py`,
  `tests/test_hand_gate.py`, `tests/test_gate_queue.py` and the others that pass `gate_jobs`.
- **Downstream:** every builder report and behaviour check whose `## Evidence` the factory judges.
  No host file and no config key changes.
- **Contracts:** the evidence record's format (`build/*.evidence.md`, vouched). Records holding
  none of the characters named above don't change. The citation key (477) doesn't change.
  `factory.py` never imports `sdlc.py`; core's copies in `factory_records.py` stay pinned to
  `factory.py`'s (`tests/test_modules.py`). The `machine` dict is printed by `config` and `start`,
  read by no host file.

## Constraints

- A record already written reads the same as before.
- No new refusal: anything a citation matched before still matches.
- Runs on Windows: write with `newline="\n"`.
- A gate's weight, the turns and the order slots are taken in don't change: only the parameter
  that was always 1 goes.

## Open questions

- Should the record split on `\n` alone, or escape the other break characters as it writes them?
  Splitting on `\n` alone keeps the record's text exactly what the session ran.

## Approach

In `evidence.py`, teach the quote scanning `_split()` and `_still_open()` share that `$'` opens an
ANSI-C quote, in which `\` escapes the next character and `'` alone closes it. Reuse what
`_command_words()` already knows (477) rather than a second rule. Then write and read a recorded
call's lines with `text.split("\n")` rather than `splitlines()` (`_indented()`, and the parser
that strips `EVIDENCE_INDENT`), so a U+2028 or `\x1c` stays inside its line. Add tests for
`$'it\'s'` splitting, `_still_open()` on it, and a recorded `$'\u2028'` call that a citation
matches, each failing first. Show that an existing record fixture reads unchanged.

Separately, drop `gate_jobs` from the six slot functions and the `machine` dict, in `factory.py`
and in `factory_records.py`'s copies together, with every caller (`sdlc.py`'s hand gate
included). Rewrite or remove the tests that pass a turn count, keeping what they prove for the
one-turn pool. `tests/test_modules.py`'s pins and the full gate show nothing else moved.
