
Resolved from the code:
- **Where the autopilot and instructions bands go:** under the header, in today's order: autopilot, then the Machine strip, then instructions, then the board (R13). The autopilot band carries the page's red border and is about the whole run, so it stays first. The instructions are about the queue, so they sit right under the strip. The pinned `#autopilot` and `#instructions` markup is kept.
- **What a factory run's end means:** the approver's last costs row before the landing began. That is close's `ready` mark in `_lead_marks()`, read from `timed_rows()` and `land_sinces()`, so the card and `Sdlc-Lead` agree (R1). The start is the first timed row, or `builder.sessions`' mtime before any row exists.
- **Which status note each file gets, and from where:** listed in R2. Each comes from a parser `factory_records.py` already has (`VERDICT_RE`, `DECISION_RE`, `KEPT_RE`/`DROPPED_RE`, `gate_attempts()`, `reading()`), with gate records shown only while vouched. `notes.md` and `findings.md` notes come from what `_entry()` already reads.
- **Pinned strings:** kept are every `COLUMNS` entry and `who` string (the Landing `who` included), the column-head grid, the B/L labels, `STEP_WORDS`, the bar's `aria-hidden`, and the one `JSON.stringify`. Changed, with their tests edited in the same change:
  - the Seeds button's visible text (its accessible name stays `N open seeds`);
  - `#totals`, to `N open · base <trunk>`;
  - `columnOrder()`, with attention first at every width, replacing `test_needs_you_comes_first_at_phone_width_and_nowhere_else`;
  - the repaint key's array, if `NARROW` no longer shapes the DOM;
  - the strip's wording, in MACHINE.md's quote and `tests/test_gate_queue.py`'s.
- **Nit rows' group:** `ready`, since `READY_RULES` holds `nits` (R3).
- **Nits:** the prompt offered none and the intent names none, so none is taken in and the Requirements section has no `Nits taken in:` line.

Left for the person:
- **A clock for a change built by hand:** the spec shows none. The other choice is the time since `opened:`, which would show the change's age rather than a run's work. That reads differently from a factory card's clock beside it.
- **What `localStorage` keeps, and under which key:** the spec keeps the theme for every board on the port (`sdlc-board-theme`, a preference about you, not a repo). It keeps collapse-all per repo (`sdlc-board-collapsed:<repo_id>`), and per-card overrides in memory only, lost on reload. Keying the theme by `repo_id` would let two repos served on one port differ. Keeping collapse-all for every board on the port would make it follow you between repos. Persisting the overrides would mean a stored list per repo, written as plain text, never JSON.
- **The factory count and total cost that `#totals` shows today** (`M by the factory · $X API-equivalent`): the spec drops them from the header, since each card shows its own cost. Keeping them would mean a third line under the repo name, or a `title` on `#totals`.
