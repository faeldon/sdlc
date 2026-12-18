VERDICT: PASS

- FINDING: The change says "no agent session can write the ledger", but that only holds for the `instruct` command. Agent sessions run with `--permission-mode` from config, which can be `bypassPermissions`. In that mode a builder or resolver session can append a forged `{"kind":"line","by":"person",…}` row straight to `<git-common-dir>/sdlc-factory-supervisor.jsonl`. Nothing would detect it: `decisions.md` has `session_edits()` and `person_chain()` watching it, but this ledger has no equivalent. The build and land skills then tell the supervisor to "act on what they say", treating the line as the person's own words. So a builder that has been prompt-injected gets a channel into the supervisor session, presented as the person's authority. This is not High here, for three reasons: the ledger starts, holds and lands nothing; every write still goes through its WAIT; and a same-user process can already write the git common dir, which AGENTS.md already accepts for autopilot's marker. The person should still know that `by: person` is not something the script vouches for.

## Notes

**Medium: forged ledger lines from an agent session.** This is the same issue as the FINDING above. The fix is cheap and follows a pattern the factory already uses:
- `agent` takes a digest of `sdlc-factory-supervisor.jsonl` before each session and compares it afterwards.
- Any growth the session didn't get through `instruct` becomes a `runs/edited.md` stop, the way `session_edits()` handles the files it watches. Because `instruct` refuses under `AGENT_SESSION_ENV`, any growth during a session is foreign, unless the person ran `instruct` from their own shell at the same moment.
- Separately, the skills could say "show it to the person" rather than "act on what they say" for any line whose effect isn't carried by a pointer.

**Low: one malformed row can break the readers.** `read_instructions()` (`plugins/factory/scripts/factory.py`, and its copy in `scripts/factory_records.py`) checks that `id` is a string and that each key exists. It never checks that `names` and `points` are lists of strings, or that `words` is a string. A row whose `names` is a number would raise a `TypeError` in all of these places:
- `instructions_naming()`, called by `start` → `_start_out()`
- `instruction_line()`, called by `status`
- `i.names.join` in `board.html`, which stops the page's `render()`

Only `released_by()` survives it, because of the `except Exception` in `_land_close_step`. The fix is to type-check those fields in both copies and count a bad row in `problems`, as a missing key already is.

- NIT: scripts/factory_records.py:397: `read_instructions()` should reject a row whose `names`/`points` aren't lists of str or whose `words` isn't a str, so one bad row can't crash status, start or the board {robustness S med}
- NIT: plugins/factory/scripts/factory.py:7539: `--names` checks a change number with `str.isdigit()`, which accepts digits like `²` or `١٢٣` that `int()` or `names_change()` may then mishandle. The spec names `DEP_ID_RE`, so use it {robustness S low}
- NIT: scripts/sdlc.py:4203: `instruction_line()` prints `words` raw to the terminal. A row carrying ANSI or control characters (only possible if forged, since `json.dumps` escapes them on write) could rewrite the status display. Strip C0/C1 control characters before printing {robustness S low}

**Done well:**
- The words come only from a file and never from argv. A test checks that the parser has no option that takes them.
- The ledger is written with `_record_write(append=True)`, which won't follow a symlink and uses `newline="\n"`, under its own lock with bounded retries. `_highest_id()` counts rows that are only partly readable, so an `S<n>` is never handed out twice.
- The readers take no lock and write nothing.
- The board builds every node through `h()`, i.e. `createTextNode`, so there is no HTML injection from the words.
- `instruct --close` checks under the lock that the line exists and is still open.
- `--until lands:` and every `--points` pointer are checked against real state before anything is written.
- It adds no dependency and runs no host command.

**What I checked:**
- `git status` and `git diff` for `factory.py`, `landing.py`, `factory_records.py`, `sdlc.py`, `board.py`/`board.html`, and the build and land `SKILL.md` files.
- The `h()` helper in `board.html`, `_record_write()`, `ENTRY_ID_RE`, and `session_edits()`.
- Where `--permission-mode` is passed to agent sessions.
- The agent-refusal tests in `tests/test_supervisor.py`.
- The gate record `build/round-1.gate.md`: PASS, `./check.sh` exit 0. I didn't rerun the gate.
- `decisions.md` D1–D3: none of them is a security matter.
