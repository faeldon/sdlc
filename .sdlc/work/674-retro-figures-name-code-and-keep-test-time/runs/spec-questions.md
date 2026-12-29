
**Questions left for you:**

- **The new "write made with no WAIT" (Contracts touched).** The spec has `retro` keep its test reading in the git common dir, which `retro-commit` then renders. This is the notes' recommendation, but it changes AGENTS.md's "five writes made with no WAIT" to six, and `retro` stops being "read-only but for its report". If you'd rather not move that contract, each other way has a cost:
  - The report runs `retro.test_times` itself: this reverses two pinned tests, and the main lock can be held for up to 600 seconds.
  - `retro-commit` runs it before taking the lock: a host whose command runs its suite runs it twice per retrospective.
  - The skill writes a draft: the model copies the figures by hand.
- **One change or two?** The spec is written as one change, as the intent asks. Part A (R14–R23) and part B (R1–R13) share no file and are numbered so the plan can split them. The notes recommend two, part A first: part B edits `templates/`, which is irreversible.
- **Widening the lookback: not taken.** The seed's text and the notes both say "let the lookback cover the window". The intent's Outcome doesn't, and leaves it open; the intent wins, so it's out of this spec. Your choices:
  - Widen to the window, with a pair threshold of a tenth of the changes read, never under 3 (13 at 124 changes). How many pairs reach that is unmeasured. The pruning pass would need to keep its own 30, or `tests.drifted` moves.
  - Keep 30, as now. The per-kind cut alone fixes the crowding.
- **When a kept record goes stale: two days (`MAX_AGE`), as the impact map's does.** That means building the record within two days before each retrospective. A longer age means fewer builds, but figures that trail the code.
- **Sequencing with 672 (entry 2026-12-29-4).** Both edit `scripts/retro.py` and `tests/test_retro.py`. The scaffold's frontmatter is left unchanged, so `depends_on:` is empty; set it if part B should wait for 672.

**Answered from the code or the intent:**

- **Which run leaves the report and the tally?** A by-hand build, `tests/suite_tally.py build`, made the way `tests/impact_map.py build` is (R17). No gate does, per the intent's constraint. Counting inside the impact-map build is rejected because coverage inflates the seconds.
- **Names for the rows that aren't a code unit:** `tests/` for starts made by test code itself. Each stand-in program gets the tracked path of what runs: `tests/fake_gh.py` for `gh`, not the notes' `tests/conftest.py::FAKE_GH`, because conftest only writes a stub that loads `tests/fake_gh.py`. `claude` is `tests/conftest.py::FAKE_CLAUDE`, since its program text lives in conftest.
- **Is the measuring module kept, and where?** Yes, as `tests/suite_tally.py`, off unless `SUITE_TALLY_DIR` is set (R14). It installs in `pytest_configure` and sets `__wrapped__`, so it chains after conftest's `_spawn_git` in either load order (R16).
- **Do the lists change shape in place or sit beside the old ones?** In place, keyed by kind. The intent's *Adds or removes* says the cut "replaces the mixed lists, it does not sit beside them". A `mixed` pair list is added (not in the notes) so pairs across kinds stay reachable without crowding `code`.
- **Does the due rule change?** No. The intent's constraints rule out a widened due rule, and `test_due_is_slow_or_drifted` stays unchanged.
- **Should `TEMPLATE_READS` list the Tests section?** No; it's optional. `{{experience}}` is the precedent: it is read back by the next retrospective but is optional, since a missing section only reads as `—` (R10).
- **Nits:** the prompt offered none, so none are taken and the Requirements section has no `Nits taken in:` line.
- **Design notes I didn't read:** the research folder the notes point to (its README, the four appendices and the `data/` tables) wasn't read. I read only `data/spawnprof.py`, the measuring plugin, to design the kept copy. The figures the notes quote from the rest are taken as given and appear only in Verification as expected values.
- **What the notes decided and where it went:** the person's decisions (improve the existing passes, keep it host-generic, keep this repo's measuring in its own config, this seed before the survey seed) shape the whole spec. Each item in the notes' "Turned down" list, and the Cut lists, is under *Alternatives rejected*.
