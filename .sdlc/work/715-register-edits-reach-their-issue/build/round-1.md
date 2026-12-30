Both faults are fixed, with tests written first. The full check passed: ruff, the static tests, the whole suite and `claude plugin validate --strict`. Everything is left uncommitted. Nothing in this change is untestable.

## Slices built

**1. An edit reaches the issue's title and body.** `edit_holder()` in `scripts/trackers/github.py` now takes an optional `title`, passed to `gh` as its own argument. A new step, `_Run.retitle()`, runs after the labels for an idea or a bug that isn't changing kind across the nit line. It compares the issue as read fresh with the entry's title and `seed_body()`, both trimmed, and writes both through `once()` under `title:<number>:<digest>` when either differs. It leaves an issue alone when:
- it carries the `sdlc` label (a change has taken it);
- an `adopt:` record names it;
- the entry, as it was or as it becomes, was filed from that issue (`filed_from_itself()`);
- its body lacks this seed's own marker. I added this one; it's the default decision below.

**2. An edit back to an earlier value is written again.** When a write that sets a value is recorded `done`, the records of other values for the same target are dropped (`SETS`, `_supersede()`), in `once()` and for the run's own `update:`/`set:` keys in `write()`. The newest record stays, so a rerun still skips it. A post also drops its id's `edit:` records, since that comment is left behind.

The tests showed I also needed `_forget_holder()`. When `close()` shuts a holder, it drops the `open:`, `open-nits:` and `adopt:` records that would hand that issue back. Without it, a nit sent back to a theme whose issue had since closed was posted on the closed issue. It then dropped out of the register while the command still exited 0.

**3. Docs.** `docs/REFERENCE.md` (what an edit writes, and the send record), `docs/CONTRIBUTING.md` (`edit_holder`'s new argument), and the module and `_update()` docstrings.

**4. One existing test changed.** `test_register_move.py::test_a_proposed_move_follows_the_register_on_its_base` looked up the idea's issue by its first title after the entry was retitled, which was the first fault. It now finds the issue under its new title, and asserts the old title is gone.

## Tests added (`tests/test_register_github.py`)

- `test_a_new_title_or_kind_reaches_the_issue[title|kind]`
- `test_an_edit_keeping_title_and_kind_makes_no_extra_call`: a guard against extra calls
- `test_an_issue_someone_filed_keeps_its_words`: `Issue:` line kept or dropped, with the send record on this machine or another's
- `test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone`: record here, another machine's, or here with the seed's marker planted in the body by the person who filed the issue
- `test_a_change_s_issue_keeps_its_words`
- `test_an_edit_back_to_an_earlier_value_is_written`: text, title, priority, theme, a nit's theme, and kind across the nit line, each set B, A, B, A. Each step checks what `entries` reads and the issue's state, title, labels and body.
- `test_a_stopped_return_to_an_earlier_value_reruns_once[lag False|True]`: two entries, five writes, a stop at each write, with and without a lagging listing
- `test_a_set_back_to_an_old_value_is_no_rerun`

## Proof each test can fail

Each break was made with Edit, the named tests run, then restored with Edit and run green:
- **Retitle step not called** from `_update` → `test_a_new_title_or_kind_reaches_the_issue[title, kind]` failed on the title and body asserts.
- **No-change comparison removed** → `test_an_edit_keeping_title_and_kind_makes_no_extra_call` failed, 3 writes against 2.
- **"Entry as it was" check removed** → `test_an_issue_someone_filed_keeps_its_words[another machine's-dropped]` failed on the issue's title and body.
- **`sdlc`-label check removed** → `test_a_change_s_issue_keeps_its_words` failed.
- **`adopt:` record check removed** → `...issue_line_is_gone[here, a marker planted]` failed.
- **Body-marker check removed** → `...issue_line_is_gone[another machine's]` failed.
- **Retitle without the send record** (calling `edit_holder` directly) → `test_a_stopped_return...[True]` failed: the lagging rerun sent the idea's title a second time.
- **No supersede in `once()`** → all six `test_an_edit_back_to_an_earlier_value_is_written` cases and both stopped-run cases failed.
- **No supersede in `write()`** → `test_a_set_back_to_an_old_value_is_no_rerun` failed: exit 0, no refusal.
- **`_forget_holder()` not called** → `test_an_edit_back...[nit-theme, kind]` failed at step 2: `entries` read `None` for the entry.

## Notes

Two unticked lines in `notes.md`: the same fault in `_post_once()` (design notes and verdicts), and the closed-holder data loss that `_forget_holder()` fixes. No `plan.md` was written.

- DECISION: [default: spec] Rewrite an issue's title and body only when its body carries this seed's own `<!-- sdlc:seed:<id> -->` marker, besides the Approach's label, `adopt:` and entry checks? Going ahead with it.
  - OPTION: require the marker — another machine can still tell a filed issue once an edit has dropped its `Issue:` line; the body can only stop a write, never cause one
  - OPTION: the Approach's checks alone — fewer rules; on another machine, a later retitle overwrites the filed issue's title and body
  - WHY: the Approach's checks miss that case, and the `[another machine's]` test showed the filer's words being overwritten
- FINDING: The second fault reached further than the intent says. An entry whose holder closed and that later came back (a nit's theme issue emptied, or a seed's own issue closed by a retag into `[nit]`) was posted on the closed issue and dropped out of the register, while `inbox-commit` exited 0. Every record that hands back a holder (`open:`, `open-nits:`, `adopt:`) kept it after the close. `_forget_holder()` fixes it here.
- FINDING: `_post_once()`, used for design notes and triage verdicts, has the same skip-for-good fault. Notes or a verdict set back to text an earlier run posted are skipped, so the replaced one stays newest on GitHub. It's outside this change's files and is listed in `notes.md`.

No `SKIP REVIEW` lines: this diff changes behaviour, and it touches `scripts/register_github.py`, which this repo lists as sensitive.

## Evidence

- `uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4`: before the code, 10 of the new tests failed, each on the faults described; after it, 95 passed.
- `uv run --group dev pytest -q tests/test_register_move.py -n 4`: 35 passed after the test update.
- `uv run --group dev ruff check .` and `ruff format --check .`: clean.
- `factory.py check 715`, first run: red on `test_register_move.py::test_a_proposed_move_follows_the_register_on_its_base` (`KeyError: 'Reopen drafts'`), the test that pinned the old title. Second run, after updating it: green, ending `✔ Validation passed`. A third call said the code had already passed (12:24:28Z) and ran nothing.
- Docs search: `git grep -n "edit_holder"` across docs, README, plugins and scripts found only `docs/CONTRIBUTING.md:634`, now updated. `git grep` for `sends.json`, "nothing twice" and the edit wording found `docs/REFERENCE.md` at 1363, 1518–1519 and 1537. Only 1518–1519 (the send record) needed a change; the edit wording it found nearby is updated too.
