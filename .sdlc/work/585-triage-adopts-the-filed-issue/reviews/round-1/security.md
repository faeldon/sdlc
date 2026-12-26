VERDICT: CHANGES

- CHANGE: scripts/sdlc.py:13924 (`_closes_report`), scripts/register_github.py:974 (`filed_by_someone`), scripts/register_github.py:942 (`adopt`): R11's guard, that a change built from an outsider's issue never lands without a person, now depends on text the outsider can edit. Before this change, an outsider's request reached the landing as a number on the intent's `closes:` line. The ledger keeps a copy of that line that a branch can't edit (`factory.intent_closes`, 219), so the `issue` signal always fired. This change takes the change's own number off `closes:` (R10). The signal now comes only from `filed`, which is true only while the issue body holds a line reading exactly `<!-- sdlc:filed -->`. On GitHub, whoever opened an issue can edit its whole body at any time, including the part the plugin wrote. The filer can clear `filed` in two ways:
  - **Remove the mark.** After a change takes the issue, the filer deletes or alters the `<!-- sdlc:filed -->` line. `filed_by_someone()` then returns False, `filed_unread` is never set, and `land_signals()` adds no `issue` signal. The factory's landing then approves itself as `Sdlc-Landed: by=auto` on work built from that outsider's request, unseen. The build gives them a window of minutes to hours.
  - **Plant a seed marker.** Once triage posts `Filed as <id>` publicly, the filer adds `<!-- sdlc:seed:<id> -->` to their body. GitHub doesn't render the comment, so it can't be seen on the issue page. `view()` takes it as a body marker, and `adopt()` sees `SEED_RE` in the body and writes no `FILED_MARK` at all. The result is the same: no signal, and later `sync` rewrites the whole body.

  Fix: decide `filed` from records the filer can't write, never from the issue body:
  - The seed's entry, which `seed_of(home, own)` reads from a member's comment: `filed` holds when `sdlc.entry_issues(entry)[0] == own`.
  - Better, also a ledger record that `open-seed` and `opened_intent()` write when they drop the change's own number from `closes:`. They already know it. `land_signals()` would read that record the way it reads `intent_closes(folder)`, so a branch can't edit `filed` out either. That backstop is the one 219 gives `closes:`, and the new signal lacks it.

  Keep the body mark only for what `sync` keeps, and as an extra OR in the signal. Add a test where the body loses the mark, or carries a planted seed marker, after take-up, and the landing still carries `issue`.

## Notes

**Trust boundaries considered.**
- The filer's issue body and title, and their later edits: untrusted, from any GitHub account.
- Comments by people who aren't members: untrusted. `_entry_of()`, `_marked()` and the notes path still require `TRUSTED`.
- The entry's `Issue:` line: written by a member at triage.
- What the factory's landing reads in `preflight` JSON: produced by the branch's own script.

**STRIDE.**
- Tampering and elevation (the filer edits their body to drop the guard): the CHANGE above.
- Spoofing a seed id: Medium, below.
- Injection: none found. Every body goes to `gh issue edit --body-file -` through stdin, with no shell. `issue(number)` passes `int(number)`. Every comment the change adds (`Filed as … on this issue`, the split wording) is fixed text with ids and numbers filled in, and none names the agent.

**Medium findings.**
- **A planted marker can steal another seed's id** (scripts/register_github.py:296). On an adopted issue, `view()` still reads `SEED_RE` from the body, which the filer wrote. The spec (R4, *Contracts touched*) says a filer's body is never read into the register, so this breaks the spec.
  - A filer whose issue number is lower than another seed's issue can add `<!-- sdlc:seed:<that seed's id> -->` to their body. `setdefault` then maps that id to the filer's issue.
  - `adopt()` for the real seed then fails with `isn't marked as <id>'s issue`, so no change can take that seed up.
  - Writes stay safe: `_Run.holder()` finds an existing entry's holder through `entries`.
  - Fix: on a holder that carries a member's entry comment, take the seed id from the comment, and make a body marker that disagrees with it a `problems()` line. Alternatively, trust a body marker only on issues the plugin opened.
- **A non-member can turn adoption off** (`adoptable()`, `NOT_ADOPTED`). An outsider can post a marked comment on their own issue to make it non-adoptable. The only effect is today's behaviour, a separate issue, so this is harmless.

**Low findings.**
- **A missing issue reads as "not filed"** (scripts/register_github.py:976). When the change's own issue isn't in the cached view (a seed label removed by hand, or the issue closed), `filed_by_someone()` returns False rather than "can't tell". The fix above makes this moot. Otherwise, treat "absent from the view" as `filed_unread`, in keeping with the spec's "errs towards the signal".
- **The filer's edits can race `sync`.** The spec accepts that an edit between `sync`'s read and its write can be lost. Only the integrity of the filer's own text is at stake, and it is accepted and named.
- **D2 (Windows `\r\n`) is not a security issue.** It is a byte-for-byte fidelity problem, recorded by the builder.

**Done well.**
- Adoption labels the issue before posting the entry, under `REGISTER_SENDS` keys, so a rerun can't post the entry twice.
- An `Issue:` number GitHub can't read fails the write with a reason and never falls back to opening a copy.
- `adoptable()` refuses an issue that is closed, belongs to a change, has landed, or already holds a register mark.
- `mark(label=False)` leaves an adopted issue out of the `triaged`, `dangling` and withdraw paths.
- The tracker still never reads `.sdlc/`: core hands it the mark as `keep_from`.

**What I checked.** I read `intent.md`, `spec.md`, `decisions.md`, the round-1 gate record (PASS, scope round) and the diff of `register_github.py`, `sdlc.py`, `trackers/github.py`, `landing.py`, `factory.py` and `autopilot.py`. I also read the R11 tests: `test_a_filed_own_issue_is_an_issue_signal` and `test_preflight_names_a_filed_own_issue`. Neither covers a body whose mark was removed or a planted seed marker. I ran no tests.
