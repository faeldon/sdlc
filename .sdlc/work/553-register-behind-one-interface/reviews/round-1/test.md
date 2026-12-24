VERDICT: CHANGES

- CHANGE: tests/test_register_edits.py:303: [code] The new edit-file reader gives a misleading refusal for a malformed verb line. `Update 2026-10-01-1:`, `Set 2026-10-01-1 theme: x` and a fenced entry each got only "line 1: neither a `Retire <id>: <reason>` line nor an entry", which never mentions `Update` or `Set`. Make the edit-file refusal name every accepted form (`Retire <id>: <reason>`, `Set <id> <Priority|Theme|Issue>: <value>`, `Update <id>`, an unfenced `## [<id>] …` entry). Add cases for those three shapes that assert that text. The "a stray line" case asserts only `line 1: `.
- CHANGE: tests/test_register_edits.py:275: [code] `REFUSED` mostly asserts the diagnosis and not the mend, so dropping "take a new id from `next-entry`" or "fence it" leaves every case green. Assert the fix text in each case. Where a message has none, add it: an id not in the register, two operations on one id, a repeated key line, an unclosed fence, and an update or set that changes nothing. Also add the missing case for `` `Update <id>` is there twice ``, which no test reaches.
- CHANGE: tests/test_register_edits.py:314: The edit file is a new reader of agent-written text, but it is tested only on short invented entries. Add round-trip cases (file, then update, then retire) built from several real entry shapes copied from the register's history, with names neutralised. Include a multi-paragraph idea, a nit with `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:`, a bug with `Severity:` and `Issue:`, and an entry holding a list or a code block.

## Notes

**Requirement coverage.** R1–R19 each have a test that would fail without the change. R20–R23 are covered by `checks.md`. The builder reports breaking the code for R1–R19 and seeing each test go red; I did not repeat that.

**Nits**
- NIT: scripts/sdlc.py: no test passes `--reason` together with `--from`, so the new "a reason is on the file's `Retire` line" refusal can be removed with the suite still green {tests S med}
- NIT: scripts/retro.py: the `except BaseException: undo()` around writing the report has no test; make `retro_report` raise and assert the register is put back {tests S med}
- NIT: scripts/retro.py: neither `inbox-commit --from` nor `retro-commit --from` has a test for `write()` refusing ("the register wasn't written") {tests S low}
- NIT: tests/test_skills.py: `test_the_edit_file_is_written_only_after_the_yes` reads only `SKILL.md`, so a side file such as retro's `insights.md` could name the edit file before the WAIT {tests S low}

**Well covered**
- Each operation is compared byte for byte, including CRLF endings and fences.
- The commit from `--from` is compared with the hand-edit commit, tree and message.
- Refusals in `test_bugs.py` and `test_output_checks.py` run in both forms.
- The second-backend test stores entries as JSON in another path and runs a whole close.
- The retrospective's lock and its undo after a refused commit are tested.

**Checks in `checks.md`** (read, not run). I expect all four to pass now, to fail without the change, and to leave the tree unchanged.
- *The four skills shrank*: compares byte counts against `$SDLC_BASE`, so unchanged files fail it.
- *The docs name the interface*: greps flattened text or single tokens. The wording it looks for is in the diff and `AGENTS.md`.
- *The register module gets the deep review*: reads `review.sensitive` from this checkout's config.
- *Close deletes a fixed bug's entry*: rejects the old wording and requires the new in all three files.

**Run.** The gate record says `GATE: PASS` (`./check.sh --round`, `Scope: round`, exit 0, tree unchanged). The 80 lines it keeps show no test count.

I ran no pytest tests. I ran one read-only Python probe:
- All 153 distinct entries in the last 150 register commits pass the read-back check (`_lost_lines`).
- The three malformed inputs in the first CHANGE each returned only the `Retire`-line message.
