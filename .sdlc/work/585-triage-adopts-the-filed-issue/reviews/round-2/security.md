VERDICT: CHANGES

- CHANGE: scripts/register_github.py:988 (`filed_by_someone`), scripts/sdlc.py:13925 (`_closes_report`), plugins/factory/scripts/factory.py:2587 (`cmd_start`): A filer who closes their own issue can still clear R11's `issue` signal on a change that was opened by hand with `/sdlc:intent` and then built by the factory. GitHub lets the person who opened an issue close it. `fresh()` lists open holders only (`holders(... --state open)`), and `view()` skips any holder that isn't `OPEN`, so a closed issue N is in neither `seen["issues"]` nor `seen["entries"]`. `filed_by_someone()` then gets no entry and an empty body, and returns False, so preflight sets neither `filed` nor `filed_unread`. Factory-opened changes are still protected, because open-seed and autopilot now write `record_own_issue()`. A hand-opened change has no ledger record of its own number: `cmd_start` runs only `record_closes()`, which records `closes:`, and R10 now keeps N off it. So nothing still says the change came from an outsider. The attack: the filer closes the issue after `/sdlc:intent` takes it up, the landing finds no other risk signal, and it approves itself as `Sdlc-Landed: by=auto`. Before this change the same path carried `closes: [N]`, so 219's ledger copy always fired the signal. Builder's D4 sees the hand-opened gap but only through a branch editing its own `sdlc.py`. Closing the issue needs no access to the repo at all. The fix has two parts:
  - **Record N while it can still be read.** In `cmd_start`, next to `record_closes()`, call `record_own_issue(root, folder, own)` when `sdlc.py closes <id>` reports `filed`. A later close by the filer then can't erase it. The same applies to the `agent` path's `record_closes` at 11159.
  - **Err towards the signal.** In `_closes_report()`, when the change's intent names a seed (`idea:`) and its own number is missing from the open view, set `filed_unread` (for example "#N isn't open in the register") rather than nothing. This is the spec's own "errs towards the signal". Round 1's Low finding about a missing issue said a later fix would make this moot, and it doesn't for this path.
  - **Test it.** Add a test where the own issue is `CLOSED` after take-up and the landing still carries `issue`.

## Notes

**Round 1's kept change was made.**
- **The member's entry decides.** `filed_by_someone()` now asks `filed_from_itself()`, which reads the `Issue:` line from the entry, and only a `TRUSTED` comment can supply that (`_entry_of`). The filer can no longer clear `filed` by deleting `<!-- sdlc:filed -->` from the body.
- **A planted seed marker no longer works.** `adopt()` takes `own` from the entry, not the body, so it writes `FILED_MARK` anyway.
- **The ledger backstop is in for factory-opened changes.** `record_own_issue()` runs in `cmd_open_seed` (13820) and autopilot's `open_seed()` (1364). Autopilot holds the change if the record fails, and open-seed refuses. `land_signals()` reads the record through `intent_closes()`, as 219 does.
- **Tests now cover the bypass.** The new tests check the removed mark, the planted marker and the ledger record. The builder broke the code under each one and saw it fail.

**Round 1's Medium finding (stealing another seed's id) is fixed.** `view()` now takes an idea's or bug's seed id from the member's entry, and the body marker only counts when no entry exists. One narrow gap is left, rated Low below.

**Trust boundaries / STRIDE.**
- **Untrusted input.** The filer controls the issue body, the title and the issue's open or closed state. A non-member's comments are untrusted too, but `_entry_of`, `_marked` and the notes path still require `TRUSTED`.
- **Tampering (body).** Covered by the entry and the ledger.
- **Tampering (state).** The filer closing the issue is the CHANGE above.
- **Injection.** None. Bodies go through `--body-file -` on stdin, `issue()` uses `str(int(number))`, and no shell is involved. The new comment wording is fixed text, and nothing names the agent.

**Low.**
- **A seed id can still be stolen if a run stops at the wrong moment.** `filed()` labels the issue before `post()` puts the entry on it. If a run stops between the two, `view()` falls back to `said`, the body marker the filer wrote. A planted `<!-- sdlc:seed:<other id> -->` on a lower-numbered issue would then win `setdefault` for that other id until the rerun posts the entry. Fix: don't take an id from the body marker on an issue the plugin didn't open. A pending `adopt:<id>:<N>` key in `REGISTER_SENDS` already tells you which issue is mid-adoption.
- **D2 (Windows `\r\n`)** is a fidelity issue, not a security one, as noted in round 1.

**What I checked and ran.**
- **Read:** the round-1 review, `round-2.md`, `decisions.md`, `spec.md`, the round-2 gate record (PASS, `Scope: round`), and the diffs of `register_github.py`, `sdlc.py`, `trackers/github.py`, `landing.py`, `factory.py` and `autopilot.py`.
- **Ran:** a scratch script (since deleted) that calls `view()` on holders in each state. A `CLOSED` holder drops out of `issues` while an `OPEN` one stays. `holders()` only lists `--state open` anyway.

I ran no gate or tests.
