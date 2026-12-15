
**Resolved from the code**

- *Is any command reached through a hub "the whole script, as today"?* No, and it isn't today
  either. `_bounded()` takes a hub into the reach but never puts it in the next frontier, so a
  command that reads only a hub is never reached. Hub-only reach runs no starting test today. This
  change keeps the reach exactly as it is and only narrows *which* starting tests a reached entry
  picks, so it adds no hub miss and widens no hub case.
- *Do fixtures `conftest.py` provides need their own rule?* No. `tests/conftest.py` has five autouse
  fixtures that every test runs, so a change to it stays whole-suite (R8). Its fixtures read by
  parameter name are already counted by `code_names()`. For other helpers, importing them, or
  naming them as a word (which covers `import_module` and reads by path), is the rule (R7). A
  helper named in `conftest.py`'s text widens (R8).
- *Does a test that runs a script through a path the selector can't read get dropped?* No. Today's
  docstring already says an unreadable argv "starts nothing here", and that stays. Only the readable
  `--script` and own-path cases that name no known script fall back to "any script" (R3).

**Left for the person**

- *Which 20 changes the replay covers (R14).* Proposed default: the last 20 changes closed on the
  base branch (the newest 20 `Close` commits on the first-parent line). That gives more varied
  diffs, but some were built by hand, so no round ever ran the selector on them. The other choice is
  the last 20 that went through the factory (a `build/round-*.gate.md` in their landed folder). It
  matches what rounds actually ran, but reaches further back, onto trees where today's selector
  rules were partly absent. Either way the landed diff stands in for the round's, a superset.
- *How much of R6 to hold to if the helper command position proves hard to read.* If the builder
  can't place the command position through `factory_helpers.py`'s runners reliably, R6 still holds
  for direct calls, and helper calls read as "any command". That costs part of Outcome 3, and the
  replay would show how much. Accept that fallback, or send it back?

**Nits offered**

- Took none. Each offered nit's path is one this design doesn't edit.
- Left 2026-12-14-26 (round-corpus failing-test lines, S, same theme): this change only runs
  `.sdlc/round-corpus.py` as its check and never edits it or its JSON. Taking it would put a second
  edit on the corpus inside a sensitive-path change. Say so if you want it in, and it becomes a
  requirement.
- Also left, all on paths this design doesn't edit:
  - 2026-12-08-34 (`scripts/board.py`)
  - 2026-12-08-36 (`tests/test_factory.py`)
  - 2026-12-10-10 (327's `notes.md`)
  - 2026-12-13-3 (`tests/test_land.py`)
  - 2026-12-13-9 (`tests/conftest.py`)
  - 2026-12-13-18 (`tests/test_gate_queue.py`)
  - 2026-12-14-29, 2026-12-14-30, 2026-12-15-2, 2026-12-15-4 and 2026-12-15-15
    (`tests/test_machine.py`)
  - 2026-12-15-1 (`scripts/metrics.py`)
  - 2026-12-15-13 (`scripts/closing.py`, `scripts/board.py`)
  - 2026-12-15-21 (`docs/REFERENCE.md`)
