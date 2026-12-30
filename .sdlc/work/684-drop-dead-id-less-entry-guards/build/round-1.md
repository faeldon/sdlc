I removed all four guards. The suite agrees: the next-up and status tests pass, and the full gate's only red test was a timing test this diff doesn't touch.

**What changed** (2 files, 6 lines added, 11 removed):
- **`_standings()`**: the `if not e["id"]: continue` line is gone, and so are the words "with an id" in its docstring.
- **`next_up()`'s `waits`**: it now holds `[ids[t] for t in e["after"] if t in open_titles]`. The quoted-title fallback and its comment wording are gone.
- **`cmd_status`, the waiting row under `--all`**: it always prints `<id> <title> — waits on …`.
- **`tests/test_next_up.py`, `_free_and_held()`**: it keys by `r["id"]`, and its docstring no longer says "or its title, with none".
- `_next_themes()`'s `rank` guard is untouched, as the intent asks.

**Confirmed unreachable before deleting:**
- **Where every entry comes from:** `inbox_entries()` is the only source, and both register backends go through it: it parses `register_of(root).read(root)` with `parse_entries()`. That makes an entry only from `ENTRY_RE`'s heading (by way of `_heading_entry()`), which always gives an id.
- **`_standings()`:** its only caller is `next_up()`, passing `ideas` from `inbox_entries()`.
- **`waits`:** `open_titles` is built only from `ideas` titles, so `ids[t]` always exists and is never empty.
- **The `--all` waiting row:** its rows are `kept(e)` copies of `ideas` entries, each with an id.
- **`_free_and_held()`:** every row carries a parsed id: seed rows, waiting and held rows from `kept()`, and nit rows, whose `id` is `nit_entries()`'s `e["id"]`. The `nits` theme line with `id: None` is filtered out of `rows` by `i["rule"] != "nits"`.

**Proving it can fail:** there was no broken run. The Approach adds no behaviour and no test, and the deleted branches are exactly what such a run would have had to put back. The existing next-up and status tests pin the output.

**Tests:** I added none, as the Approach says.

**The lists your docs restate:** I searched README, `docs/`, `scripts`, `plugins` and `tests` for wording about the quoted-title or "with none" fallback and found nothing to update.

**The gate:** the full `check` ran remotely and came back red on one test, `test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing` (`'up to 0.5 seconds' in ''`). It is a timing test this diff doesn't touch, and it passed when I reran it locally by name. The round gate will run again. The run also warned that the gate mirror's Actions budget runs out around 2026-12-31, before the month resets.

No `plan.md` and no `notes.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff only deletes branches that no input `parse_entries()` can produce reaches, and changes no output any test or register can show

## Evidence

- `uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py`: all checks passed.
- `ruff format --check` on the same two files: already formatted.
- `uv run --group dev pytest -q -n 4 tests/test_next_up.py tests/test_status.py`: 73 passed.
- `factory.py check 684` (remote gate): red on the one `test_hand_gate.py` test above.
- `uv run --group dev pytest -q tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing`: 1 passed locally.
- `git grep` of README, `docs/`, `scripts`, `plugins` and `tests` for the fallback's wording: no matches.
