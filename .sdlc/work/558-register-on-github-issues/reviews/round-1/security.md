VERDICT: CHANGES

- CHANGE: scripts/register_github.py:274-291: `view()` checks the author's `association` for entries and notes, but not for `retired`/`moved` marks. Any stranger on a public repo can post a comment whose first line is `<!-- sdlc:retired:<id> -->` on an open holder, and it is taken as the real retirement. `setdefault` runs in issue-number order, so a lower-numbered holder's mark wins over the real one. `_retire()` (line 732) uses that mark when the entry's own comment is already marked. That happens on the rerun of a stopped retirement, which the reports explicitly tell the person to do ("Run it again: what was written is skipped"). It also happens on any later retire of an id still in `REGISTER_SENDS`, since its `retire:<id>` key never expires. Either way, `_retire()` then takes the attacker-chosen issue's seed label off, adds `sdlc:retired` and closes it. That silently retires a different seed from the register. A stranger can plant one such comment per open seed id ahead of time, at no cost. I confirmed the map by calling `view()` directly: a `NONE` comment on #3 won over the `OWNER`'s on #7 (`{'2026-12-24-5': {'issue': 3, 'comment': 900}}`). R4 doesn't allow this: issue text is untrusted, and a hostile comment must change no neighbour. **Fix:** skip any `retired`/`moved` mark whose comment's `association` isn't in `TRUSTED`, in both branches (lines 277 and 289). Add the case to `test_a_hostile_comment_changes_no_neighbour`: a stranger's retired mark on a lower-numbered holder, then a stopped retirement rerun, closes nothing but the real holder.

## Notes

**What I traced.** I followed each place where untrusted data enters:
- **Issue comments and bodies:** listed by the tracker as `authorAssociation`, then parsed in `view()`, `verdicts()`, `ids_used()` and `notes_of()`.
- **The tracker's `gh` calls:** arguments are lists with no shell, and bodies go on stdin via `--body-file -` or `--input -`.
- **The two caches in the git common dir.**
- **Entry text:** comes from the model's approved edit file and goes into titles, labels and comments.
- **`new --seed`:** takes and gives back issues.
- **The board:** reads the copy only.

STRIDE: tampering through strangers' comments is the main risk (the finding above, and the Medium below). Spoofing is limited to `authorAssociation`, which GitHub sets and which can't be forged. No secrets or tokens are touched.

**Medium**
- `scripts/register_github.py:364-377`: `ids_used()` counts entry, retired, moved and seed markers in every comment and body on every holder, open or closed, from any author. A stranger can post `<!-- sdlc:entry:<today>-<5000 digits> -->`. Then `int()` raises `ValueError` (Python's 4300-digit limit, checked on 3.14). `next_entry_ids()` doesn't catch it, so `next-entry` and filing crash until someone deletes the comment. A smaller number just makes every later id that day absurdly large.
  - **Fix:** count marks only from `TRUSTED` comments and from holders' bodies.
  - **Fix:** bound the digits in `MARK_RE`, `ANY_MARK_RE` and `SEED_RE` (say `\d{1,6}`).

**Low**
- `view()` reads `SEED_RE` and `NITS_RE` from a holder's body whatever its author. A stranger's issue can only become a holder once someone with triage rights labels it. If that happens and its number is lower, its body marker can claim a seed id or a theme. New entries and adoption would then go to that issue.
  - **Fix:** ignore body markers on issues whose author isn't trusted. That needs `author` and `authorAssociation` added to `HOLDER_FIELDS`.
- `MEMBER` covers every member of the organisation, not only people with write access to the repo. In a large org that is a wide trust set for entries, notes and triage verdicts. This is acceptable as designed, but worth saying in REFERENCE.md's section on the issues register.

**Info**
- Design notes now become public on a public repo. The spec left this for the person. R20's wording ("which everyone who can read the repo can see") is in both the idea and bug questions, which is the right control.
- Entry text posted as a comment notifies any `@name` it contains. The text is approved at the WAIT, so this is noted only.

- NIT: scripts/trackers/github.py:880: `gh`'s `--label` / `--add-label` split on commas, so a `Theme:` value holding a comma becomes two labels. Refuse commas in themes in `entry_problems()` {robustness S low}

**Done well**
- The `TRUSTED` filter is applied to entries, notes and verdicts.
- The size cap, the one-entry-per-comment rule and the open-fence check.
- Every write is recorded before and after it is made.
- The backend is read from the base branch's config, so a change can't switch its own register.
- The board only reads the copy, and `copy_only()` is scoped to one reading.
- Intake skips `SEED_LABELS`.
- Arguments go to `gh` as lists, and bodies go on stdin.
- `adopt()` checks the seed's label, its marker and that it isn't a change's already, and `_archive_seed()` refuses any issue that is neither the change's nor its seed's.

**What I checked and ran**
- Read `intent.md`, `spec.md` and `decisions.md`, and the gate record: green, round scope.
- Read the full diffs of `register_github.py`, `trackers/github.py`, `sdlc.py`, `closing.py`, `register_file.py`, `factory.py`, `autopilot.py`, `board.py` and the skills.
- Ran `view()` on a two-holder fixture to confirm the CHANGE, and confirmed Python's limit on parsing very long integers.
- Checked that no test in `tests/test_register_github.py` covers an untrusted retired mark.
