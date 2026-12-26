---
id: 585
slug: triage-adopts-the-filed-issue
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 585 — Triage on the issue register adopts the filed issue, never copies it · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every requirement here applies only with the register on GitHub issues (`register_of()` is `register_github`), except R12, which pins the file register as it is. "An adopted issue" means an issue someone filed that now holds its own seed's entry.

R1. **An idea or a bug filed from an issue is held on that issue.** `register_github.write()` files an `[idea]` or `[bug]` entry whose `Issue:` line names a first number N. N is adopted when GitHub reads it fresh as an open issue that holds no entry and carries none of these labels: a seed label (`KIND_LABELS`), `sdlc:retired`, `sdlc`, `landed`. Adopting means labelling N with `labels_of(entry)` and posting the entry comment (`entry_comment()`) on N. No `issue create` call is made, and N's body and title stay exactly as they were. `test_an_idea_filed_from_an_issue_is_held_on_it` fails on any of these (`tests/test_register_github.py`): an `issue create` call, a missing label, the entry on any issue but N, or a changed body.

R2. **Any other idea or bug is held on an issue of its own, as today.** That covers an `Issue:` number that is closed, is a change's issue (`sdlc`), is `landed`, or already holds an entry, and an entry with no `Issue:` line. A nit still goes on its theme's issue. If GitHub can't read N, the write fails with a reason and opens nothing: it never falls back to opening a copy. `test_an_entry_whose_issue_cant_be_adopted_opens_its_own` is parametrized over each case and fails if one of them adopts, or if the unreadable case opens an issue.

R3. **Adopting survives a stop.** Labels go on N before the entry is posted, and each write is under its own `REGISTER_SENDS` key (`adopt:<id>:<N>`, then the existing `post:<id>:<digest>`). A write stopped after either step and run again labels N once and posts the entry once. `test_an_adoption_stopped_part_way_finishes_once` runs with `FAKE_GH_FAIL_AFTER` at each step. It fails on a second entry comment, a second label edit, or an opened issue.

R4. **The register reads an adopted issue as its seed's.** If an idea or bug holder has no `<!-- sdlc:seed:<id> -->` in its body, `view()` takes its `seeds` id from the first entry comment on it that a member wrote and that reads as an entry. `holder_of()`, `seed_of()` and `adopt()` then find it. An issue carrying `sdlc:idea` or `sdlc:bug` with neither a seed marker nor a readable entry is a `problems()` line naming its number, and is never a seed. That includes an entry-shaped comment by someone who isn't a member. `test_an_adopted_issue_is_read_as_its_seed` and `test_a_seed_label_with_no_entry_is_a_problem` fail otherwise.

R5. **Triage tells an adopted issue once, with no `triaged` label and no parent.** `recorded_issues()` gives the first issue on an entry's `Issue:` line, when that issue holds the entry itself, this comment, under the same `<!-- sdlc:intake:<id> -->` marker: `Filed as <id> ([<kind>]) on this issue, which the change that takes it up will close.` The record carries `"label": False`.

The tracker's `mark()` takes a `label=` argument. For this record it posts the comment once, removes `needs-info`, and adds neither `triaged` nor a parent. `mark_issues()` passes over an adopted issue that is already told, so a full pass makes no call on it.

A related issue on the same line still gets `Filed with #N as <id>; follow #N for progress.` with N as its parent. A `Split from` entry held on its own issue says `Not resolved by <name>; it stays open as <id>, on this issue.` `test_triage_tells_an_adopted_issue_once` fails if any of these differ (`tests/test_register_github.py`). It replaces `test_triage_on_issues`'s assertion of a separate holder.

R6. **An adopted issue is never offered again.** After R1, on this machine or a teammate's, `intake` lists it under neither `issues` nor `dangling`, and `unmark_withdrawn()` and `withdraw_issues()` never touch it. `test_intake_never_offers_an_adopted_issue` fails otherwise. It uses a second clone with its own empty `REGISTER_CACHE` and `REGISTER_SENDS` as the teammate.

R7. **A change takes an adopted issue without erasing the filer's words.** `adopt()` accepts an issue whose seed `view()` read from its entry comment (R4). It adds the change's labels as today and sets the body to three parts, in order:
- `<!-- sdlc:<slug> -->`,
- a line holding only `register_github.FILED_MARK` (`<!-- sdlc:filed -->`),
- the filer's body, byte for byte.

A plugin-opened seed keeps today's body. `test_a_change_takes_an_adopted_issue` fails on any other body.

R8. **`sync` and close's `archive` keep the filer's text.** On the issues register, `_tracker_change()` hands the tracker `change["keep_from"] = FILED_MARK`. When an issue's body holds that line, the tracker's `sync()` and `archive()` replace only the text above it. They write the rendered body, a blank line, then the mark line and everything after it, exactly as GitHub held it. An issue without the mark is rewritten whole, as today.

`archive()`'s check of whether the body is already told compares only the part above the mark. `test_sync_and_close_keep_the_filed_text` (`tests/test_archive.py`) syncs twice, then closes. It fails if the text from the mark on differs from what `adopt()` wrote, or if the archive reads as not archived.

R9. **A dropped change gives an adopted issue back as it was filed.** For an adopted issue, `give_back()` and the tracker's `_give_back()` set the body to the text after `FILED_MARK`, byte for byte. They take off the change's labels, keep the seed's labels and leave the issue open. `_tracker_change()` gets that body from `register_github.return_body()`, which gives `seed_body()` for a plugin-opened seed. `test_a_dropped_change_gives_the_filed_issue_back` fails on any other body or state.

R10. **`closes:` never names the change's own issue.** `open-seed` writes the group's `Issue:` numbers less the change's own number. When none is left, it blanks a `closes:` line the draft held. Autopilot's `opened_intent()` is given the same numbers, less its own.
- `test_open_seed_leaves_the_taken_issue_off_closes` (`tests/test_factory_seed.py`) fails if the change's own number stays on `closes:`.
- `test_opened_intent_leaves_its_own_issue_off_closes` (`tests/test_autopilot.py`) fails on the same.
- `/sdlc:intent`'s line telling it to leave that number off is the checks.md section `intent-leaves-its-own-issue-off-closes`.

`load_change()`'s existing `closes: names this change's own issue` error stays as the backstop.

R11. **A change on a filed issue never lands without a person.** `_closes_report()`, which feeds `preflight`'s `closes` part and `sdlc.py closes`, adds `filed: [N]` when the change's own issue N holds `FILED_MARK`. When the register on issues can't be read, it adds `filed_unread: <why>` instead. The factory's landing adds its `issue` risk signal for either one, so such a change is never `Sdlc-Landed: by=auto`.
- `test_preflight_names_a_filed_own_issue` (`tests/test_register_github.py`) fails if the field is missing.
- `test_a_filed_own_issue_is_an_issue_signal` (`tests/test_land.py`) fails if the landing approves itself with either field set.

R12. **The file register is unchanged.** With `backend = "file"`, triage's `inbox-commit` and `mark-triaged` write what they write today: `triaged`, the comment and the parent.
- `tests/test_intake.py` and the file-register tests in `tests/test_archive.py` pass with their assertions unchanged.
- `test_the_file_register_still_labels_triaged` fails if `mark()` adds no `triaged` label there.

R13. **Sync never retitles an adopted issue.** The tracker's `sync()` makes no `--title` edit on an issue whose body holds the mark it was handed (`keep_from`), so the filer's title stays. Any other change's issue is retitled as today. `test_sync_keeps_a_filed_issue_s_title` fails on a title edit.

R14. **The words match the behaviour.**
- Triage's Step 4 question on issues, its Step 5 note on issues and its opening paragraph say that an idea or a bug filed from an issue is held on that issue, labelled with its kind, and that no second issue is opened: checks.md section `triage-says-it-adopts`.
- `docs/REFERENCE.md`'s table row for an idea's or bug's issue and its *Issues people file* paragraph say the same, and add that an adopted issue's body is never read and is kept below `<!-- sdlc:filed -->` once a change takes it: checks.md section `reference-names-the-filed-issue`.
- `docs/CONTRIBUTING.md`'s *Writing a tracker* names the new `issue()` call, `mark()`'s `label=` and `keep_from`: checks.md section `contributing-names-the-tracker-calls`.

## Design

**Where adoption happens.** It happens in `_Run.holder()` in `scripts/register_github.py`, the one place an idea's or a bug's holder is chosen. Before it opens a holder (the `open:<id>` key), it reads the entry's `Issue:` line through `sdlc.entry_issues()`. If that names a first number N that `self.view["issues"]` doesn't already hold, it asks the tracker for N with a new read-only call, `issue(number)`. That call returns N as `_holder()` shapes it (`number`, `url`, `state`, `labels`, `body`, `comments`), or `(None, why)`.

If N passes R1's test, `holder()` records `adopt:<id>:<N>` through `once()`. The call is `tracker.edit_holder(N, add=labels_of(entry))`, and `landed()` is true when a fresh view shows N carrying the kind's label. Then `holder()` adds N to `view["seeds"]` and `view["issues"]` (the labels, and N's real body, never a `seed_body()`) and returns N. `post()` then posts the entry exactly as it does on an issue it opened. Its existing `labels()` call finds the labels already right and makes no call.

Labelling comes first on purpose. A comment posted on an issue with no seed label is invisible to `view()`, so a rerun's `landed()` couldn't find it and would post a second entry. A label set without the entry is visible: R4's problem line names it, and the rerun finishes it.

**Why every write path, not triage alone.** The rule is in `write()`, so it applies to whatever files an idea or bug with an `Issue:` line. That is triage, and close filing a `Split from` seed that ship held in the change's `entries.md`. A split seed's issue was on a change's `closes:` line and is open with no seed label, so it is adopted too. That is the same outcome the intent asks for: one issue from filing to landing. It is named in the questions.

**Reading.** `view()` keeps its body marker as the first source of `seeds` and falls back to the entry comment (R4). It also adds a problem for a seed-labelled holder that yields neither. `ids_used()` needs no change: it already reads entry markers in comments on every seed-labelled issue, open or closed.

**Telling.** `recorded_issues()` already reads `holder_of(id)` through `held_in()`. When that equals the first issue's own number, it uses R5's comment, sets `"label": False` and leaves `parent` as None. `mark_issues()` passes `label=r.get("label", True)` to `mark()`. Its pass-over condition accepts `seen["triaged"] or not r.get("label", True)`. Without that, every full pass, close's included, would view and edit an adopted issue again.

No `triaged` label is set, so an adopted issue never reaches `dangling` or the two withdraw paths, which act only on `triaged`. That stays true after the change takes it, while it is `landed` and waiting on the push.

**Taking it up.** `adopt()`'s check becomes `seen["seeds"].get(ident) == number`, which covers both kinds of seed. It replaces the body-marker check. For an issue whose body holds no seed marker, the new body is R7's. `FILED_MARK` lives in `register_github.py`, and core hands the tracker its text as `change["keep_from"]`, so the tracker carries no copy of it.

In the tracker, one helper, `_kept(issue, change)`, returns the text from the mark on, or None. `sync()`, `archive()` and `_give_back()` build their body from it. `sync()` skips the retitle when it is not None.

**Dropping.** `register_github.return_body(holder, ident, entry)` gives the text after the mark, or `seed_body()`. `give_back()` and `_tracker_change()`'s `seed_body` use it. `_archive_seed()`'s check that the issue was already given back compares with that body, so it holds for both kinds.

**`closes:`.** `open-seed` already knows `number` when it writes `values`. It filters `group["closes"]` by `int(number)`, and with nothing left it writes `closes:` empty so the draft's own line can't survive `seeded_intent()`. Autopilot passes `[n for n in issues if n != int(number)]`. In `/sdlc:intent`'s step after `new`, the `closes:` sentence gains "but the number `new` took as the change's own".

**The landing's signal.** `_closes_report()` reads the change's own number from `view(_holders(home))["issues"]` and checks its body for `FILED_MARK`. That is the cached reading, so it adds no GitHub call when the copy is young. `landing.py`'s existing `issue` line becomes true on `closes`, the intent's `closes:`, `filed` or `filed_unread`. A register that can't be read errs towards the signal, because a wrong "not filed" would land a filer's issue with no person.

**Edge cases.**
- A filer may edit their body after the change takes the issue. Text they add below the mark is kept.
- If they delete the mark line, the next `sync` treats the issue as the plugin's and rewrites it whole. GitHub's edit history still holds every version.
- GitHub has no conditional write, so an edit by the filer between `sync`'s read and its write can be lost. The window is a second or two.
- These limits are accepted and named, not designed around.

## Contracts touched

- **One register behind `register_of()`.** Adoption is inside `register_github.write()`. No caller changes but the readers named above, and `register_file.py` is untouched (R12).
- **`recorded_issues()` is the one reader: one record per issue, written before the issue is told.** The record is still the entry's `Issue:` line. The entry comment and labels are the register's write, made by `inbox-commit` before `mark-triaged` tells the issue. `recorded_issues()` still decides the comment, and the tracker only sets it.
- **Core never calls `gh`; a tracker never reads `.sdlc/`.** The new `issue()` call and `mark(label=)` take and return plain values. The mark text comes from core in the change dict, and the tracker reads nothing of the change folder.
- **Intake skips seed issues (558 R16).** This change relies on that rule and doesn't change it. Adoption labels the issue first, which is what keeps it out.
- **An entry is read only from a member's marked comment (`TRUSTED`).** R4 takes a seed's id only from such a comment. A filer's body and comments are never read into the register.
- **Nothing public names the agent.** Every new comment and body part is fixed text with ids and numbers filled in.
- **A skill's WAIT: always Tier 2.** Triage's question on issues changes its words for what it approves: no second issue. Its options, preview and `allowed-tools` are unchanged, and no new command runs.
- **Writes before a WAIT.** None added. `issue()` reads only.
- **`[review] sensitive`.** The change touches `scripts/register_github.py`, `scripts/trackers/github.py` and `plugins/factory/scripts/landing.py`, so ship's deep review applies.
- **The factory and `sdlc` stay apart.** `landing.py` reads a new field of `preflight`'s JSON and imports nothing. `open-seed` and autopilot filter a number they already hold.
- **The landing approves itself only when no change carries a risk signal.** R11 keeps that true where this change would otherwise have emptied `closes:`. No policy changes.

## Alternatives rejected

- **The change opens an issue of its own and keeps the filer's on `closes:`.** Triage would still adopt, but `new` would claim a fresh number for the change. That is smaller: no body splice in the tracker, no change to `closes:` or the landing, and ship keeps asking per issue. It was rejected because the intent's Outcome says the change takes the filer's issue as its own, and that issue is the one its landing closes. It is named in the questions because it is cheaper.
- **The change's rendered body in a comment, the filer's body never touched.** `_change_issue()`, `_dependency()` and `archive()`'s `_holds()` all find a change by the marker in the body. Moving all three, in a sensitive tracker, costs more than the splice. The splice already keeps the filer's text byte for byte.
- **Adding `<!-- sdlc:seed:<id> -->` to the filer's body at triage.** This breaks the constraint that the filer's text is never rewritten, and the entry comment already carries the id.
- **Keeping the `triaged` label beside the seed label.** The two could then disagree. `dangling`, `unmark_withdrawn()` and `withdraw_issues()` would also start acting on an issue the register holds.
- **Subtraction: drop the body marker and `seed_body()` for every seed, reading ids only from entry comments.** This would leave one source of ids instead of two. It was rejected for now: issues that hosts already hold carry the body marker, `give_back()` and `_archive_seed()` compare bodies with `seed_body()`, and the cut belongs to its own change.
- **Adopting only on triage's path, flagged through `inbox-commit`.** This adds a flag and a second rule for the same case. A split seed's issue is just as much an issue someone filed.

## Verification

```bash
uv run --group dev pytest tests/test_register_github.py tests/test_archive.py tests/test_intake.py tests/test_factory_seed.py tests/test_autopilot.py tests/test_land.py -q -n auto --dist worksteal
./check.sh
uv run --quiet --script scripts/sdlc.py vet --strict
```

Healthy output: every named test passes. That includes the new tests for R1 to R13, and `test_triage_on_issues` with its separate-holder assertion replaced by R5's. `./check.sh` ends green: ruff, the format check, the whole suite, and `claude plugin validate --strict`. `vet --strict` reports nothing. Ship's `accept` runs the checks.md sections `triage-says-it-adopts`, `reference-names-the-filed-issue`, `contributing-names-the-tracker-calls` and `intent-leaves-its-own-issue-off-closes`, each exiting 0.

The person's alone, never a requirement's check, on a test repo with `[register] backend = "issues"` and a teammate's clone:
1. File an issue as someone without push access and triage it as an idea. Confirm that no second issue opens and that the issue shows the labels and one member's entry comment.
2. Confirm that the teammate's `/sdlc:triage` doesn't offer it.
3. Take it with `/sdlc:intent <id>`. Confirm that the issue's body shows the change, then `<!-- sdlc:filed -->` and the filer's text unchanged, and that the title is the filer's.
4. Land it, and confirm that `Closes #N` closes it.

These need a real GitHub and another account.

