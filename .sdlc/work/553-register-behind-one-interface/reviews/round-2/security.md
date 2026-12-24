VERDICT: PASS

## Notes

I found no Critical or High issue in this round's rework.

**Trust boundaries in the rework**
- **New refusal messages in `edit_file()` and `_lost_lines()`:** these now quote some lines of the edit file back. The quoted lines are only the ones that already match the strict `Update`, `Set` or `Retire` shapes: a repeated `Update <id>`, or such a line under an entry's heading.
  - An unmatched line still produces only a fixed message listing the accepted forms, with no file content.
  - The output is a JSON report printed in the user's own session. It reaches no commit message, trailer or shell. I see no disclosure through `--from`.
- **`retro-commit`:** `_register_plan()` now runs inside a `try` that catches `OSError` and `UnicodeDecodeError`. That covers its `register.read(home, "HEAD")`, so an unreadable register gets a refusal before anything is written.
  - The undo runs if the report fails to render or git refuses the commit, and on a refused git step the index is reset only for the register and report paths. Nothing else is destructive.
- **`entries`:** it now exits 1 with a refusal on an unreadable register. It is read-only and prints only what the main checkout's register already holds.
- **`register_file.read()`:** it calls `git show` with an argument list and a ref built internally (`HEAD` or a commit). No caller-supplied text reaches it, and no shell runs.
- **`skills/bug/SKILL.md`:** one grant is added, the read-only `entries *`, and `Edit` stays removed. The permissions get narrower.

**Kept doc changes, checked:**
- **REFERENCE.md:780:** the template starts the register only through `inbox-commit --from` or `retro-commit --from`; close starts it with none.
- **REFERENCE.md:1246:** `--themes` works from any checkout and commits in the main one.
- **REFERENCE.md:1090:** `sdlc.py` is the one that reaches the inbox through one interface.
- **CONTRIBUTING.md:387:** "the one code in `scripts/`", with the factory's readers named.
- **AGENTS.md:** says the factory reads the file itself and a train's `drop_entries()` edits it.

**Round 1 nit, still true** (the call is now at line 12528, after the `try` at 12508–12512 that catches the decoding error):
- NIT: scripts/sdlc.py:12495: `register.read(home, "HEAD")` sits outside the `try` that handles `UnicodeDecodeError`, so a committed register that isn't UTF-8 ends in a traceback instead of a refusal; nothing has been written by then. Move it inside the `try` {robustness S low}

**Done well**
- Every refusal says how to fix it.
- The undo on a failed report or commit leaves the main checkout as it was found.
- The kept test changes are made: the three malformed-line cases, the fix text asserted in every `REFUSED` case, and a case for `Update <id>` given twice.

**What I checked and ran**
- **Gate record:** `build/round-2.gate.md` says PASS, exit 0, scope round.
- **Read in full:** the `scripts/retro.py` diff, the `skills/bug/SKILL.md` diff and `register_file.py` lines 1–80 (`read`, `files`, `write`).
- **Read in `scripts/sdlc.py`:** `edit_file()`, `_lost_lines()`, `read_edits()`, `drop_edit_file()`, `cmd_inbox_commit()`, `cmd_entries()` and `_inbox_commit()` up to the retire loop.
- **Docs:** I searched the doc files for the edited sentences.
- **Tests:** `tests/test_register_edits.py` and `tests/test_retro.py`, filtered to register, commit, from and read: 200 passed. I ran them in the foreground with one worker (`SDLC_CPUS=1`).
