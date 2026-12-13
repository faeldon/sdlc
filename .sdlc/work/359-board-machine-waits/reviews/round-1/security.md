VERDICT: PASS

## Notes

**Trust boundaries this change touches.** The change adds three new inputs and one new place where text is shown:
1. **Hold files and the memory reading.** These are written in the git common dir by `factory.py`, and `sdlc.py machine_use()` reads them for the board.
2. **The `cause` field on gate-queue tickets.** `factory.py` adds it, and `gate_queue()`, `status` and the board read it.
3. **`runs/machine-waits.jsonl` in the change folder.** The factory appends to it, and the change's branch carries it. It is read at close (`_ready_split()`, `_idle_split()`) and by the retrospective (`pipeline_counts()`). It is the one new input that a session working on the change (the builder) could also edit.
4. **The board page,** which shows all of this.

Everything is same-user and local, and nothing new crosses a network boundary. The board still serves `127.0.0.1` only.

**STRIDE pass:**
- **Tampering / injection on the board:** none.
  - Every new node is built by `h()`, which uses `createTextNode` and `setAttribute`. There is no `innerHTML` anywhere in `board.html`.
  - `cause` is checked against `TICKET_CAUSES` (anything else reads as `unknown`) before it reaches the page.
  - `by_kind` keys come only from holds whose `kind` passes the `TICKET_KINDS` check.
  - `reading.at` has to parse as `RUN_TIME_FORMAT`, and `pressure` is reduced to a bool or None.
  - A hold's free-text `change`/`step` values are never sent to the page.
- **Read-only contract:** kept.
  - `machine_use()` opens each hold's lock `O_RDONLY` without creating it, using the same `_ticket_alive()` that `gate_queue()` already uses. It never opens a slot lock and never removes or writes a file.
  - Only `machine_slots()` clears a dead hold, through `_clear_dead_holds()`.
  - The brief `flock` that `_ticket_alive()` takes to test whether a lock is live is the pattern already in place for tickets, not a new one.
- **Denial of service on the factory:** none. Every recording write goes through `_record_write()` / `_note_cause()` / `_append_wait()` / `_read_memory()`, each of which suppresses `OSError`. A full disk or a broken record never stops a step or changes when it starts (R3).
- **Information disclosure:** the new records hold only step names, a kind, UTC stamps, seconds and a bool. There are no secrets, paths or host command output. The new `Sdlc-Lead` fields are whole minutes only, as `metrics.py` requires.
- **Spoofing:** a same-user process could write a fake hold or ticket, but that only skews a display. The intent already accepts the same for tickets.
- **Destructive operations:** the only deletions are `_drop_pair()` on the factory's own hold or ticket files in the git common dir. A hold is removed only when no process holds its lock.
- **Dependencies:** no new ones.

**Low (robustness, not exploitable).** `machine_waits()` does not filter out non-finite numbers. Python's `json.loads` accepts `NaN` and `Infinity`, and `_seconds_of()` lets `NaN` through. I confirmed this by running a row with `"pool":NaN` through the two functions: `machine_waits()` returns `nan`, and `machine_spans()` then raises `ValueError: cannot convert NaN to integer ratio`.

This contradicts the "Never raises" in `machine_waits()`'s docstring, though in practice nothing breaks badly. Close catches the error, so a change whose rows file was hand-edited this way gets `lead=failed` or `idle_split=failed` in `Sdlc-Coverage` instead of a crash, and the retrospective's sums turn into `nan` without raising. The factory itself always writes finite rounded values, so this needs a hand edit of the change's own records.
- NIT: scripts/factory_records.py:1997: `_seconds_of()` lets `NaN`/`Infinity` through (`json.loads` accepts both), and `machine_spans()` then raises (checked: `ValueError: cannot convert NaN to integer ratio`). Add `math.isfinite(value)` to the guard so a hand-edited row reads as 0, as the "Never raises" docstring promises {robustness S low}

**Open decisions D1–D3.** None of them has a security side.
- **D1:** the hand gate keeps no hold, so the strip undercounts the slots in use. This affects only what is displayed.

**What's done well:**
- Each hold's lock is taken before its content is written, mirroring the ticket's order.
- Each reader in `factory_records.py` checks types strictly.
- An unknown or old-format cause degrades to `unknown` and never raises an error.
- Holds are let go in a `finally`, so a step that fails releases its hold along with its slots.

**What I checked:**
- Read the intent, `decisions.md`, the gate record (`build/round-1.gate.md`, headed `GATE: PASS`), and the full diff of `factory.py`, `landing.py`, `closing.py`, `sdlc.py`, `factory_records.py`, `board.py`, `board.html`, `metrics.py` and `retro.py`.
- Confirmed `h()`'s implementation and that `board.html` has no `innerHTML`.
- Confirmed both `_ticket_alive()` copies open the lock `O_RDONLY`.
- Confirmed close's `except Exception` wrapping around `_ready_split()` and `_idle_split()`.
- Ran the NaN probe on `machine_waits()` / `machine_spans()` in the foreground: `uv run --quiet --group dev python -I -c '…'`, which loads `scripts/factory_records.py` by path.
- I did not run the gate.
