---
id: 608
slug: grilling-marks-a-spike
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 608 — Grilling marks a question that needs a spike, and the build offers it · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Checks marked *checks.md* are sections of this change's `checks.md`, each one `sh` block that exits 0 while the text holds. Each other check is a test in `tests/test_factory_seed.py`, or in `tests/test_factory_spike.py` where it reads the spike's own output.

1. **R1. Grilling writes the marked line.** `skills/idea/SKILL.md` Step 3's grilling notes template shows, under `## Still open`, a second bullet form: `- (needs a spike: <what would settle it>) <decision>? Recommended, not decided: <answer>. <why>`. `skills/idea/grill.md` gives the rule in *A round* and *What it hands Step 3*. A decision that neither a lookup nor the person can settle, only trying it (whether a thing is possible at all, which of two approaches holds up, how a Claude Code built-in behaves), keeps its recommendation, is marked in the round, and is filed with the tag if it is still open. One the person decides in a round is decided, with no mark. The mark is only a line in the notes, approved by the idea's one WAIT like the rest of them. Check: *checks.md* `## Grilling writes the marked line` greps both files for the tag and the rule.
2. **R2. The reader and the template are pinned together.** A test reads the fenced grilling notes template from `skills/idea/SKILL.md` and asserts that `factory.spike_marks()` finds exactly one unanswered mark in it. The test fails if either the template or the reader changes shape alone.
3. **R3. The reader handles the shapes a model writes.** `spike_marks(text)` is pure: no file, no subprocess. It returns every mark, each with its `question`, its `settles` and whether it is `answered`, plus the `findings`, the day of each `## From a spike, <day>` heading in order. A parametrized test passes all of these:
   - The tag in any letter case.
   - A `settles` text holding its own parentheses.
   - A bullet that continues on indented lines.
   - A `*` bullet.
   - A tag with no closing parenthesis. This is still a mark, its whole rest read as `settles`.

   None of these is a mark: the tag inside a code fence, the tag mid-line, and "needs a spike" in prose.

   A mark is `answered` when a spike heading, outside a fence, comes after it and before the next level-one heading. The test also feeds in `spike_section()`'s own output and asserts that it is read as findings, so the heading the reader matches is built from `SPIKE_HEADING` and can't drift from what the spike appends.
4. **R4. `seed` reports every mark, by seed.** `seed <ids>` gives `spikes`: every mark in each group seed's filed notes, read one seed at a time through the same reading `seeds_notes()` does. Each entry has `seed`, `question`, `settles` and `answered`. With no notes, or notes with no mark, `spikes` is `[]` and the rest of the output is as it is today. Test: a group of two seeds, the mark in the second seed's notes and a spike section in the first's. The mark is attributed to the second seed and is unanswered.
5. **R5. The offer writes nothing.** The offer applies when all of these hold:
   - Some mark is unanswered.
   - The lead has no seed folder yet.
   - `--without-spike` isn't given.
   - The register isn't on GitHub issues.

   Then `seed` exits 0 with `refusals` empty and gives `spike_offer`. That is each unanswered mark with its `seed`, `question`, `settles` and `command` (`/sdlc-factory:spike <seed>`). It writes nothing: no folder, no `entry.md`, no `notes.md`. `factory.py spike <seed> --begin`, run next, is not refused for a seed folder. Test: the offer case asserts that the folder is absent and that `_spike_seed_why()` gives None.
6. **R6. The way on.** In each of these cases `seed` prepares the folder as it does today, with `spike_offer` `[]` and `spikes` still listed:
   - `seed <ids> --without-spike`.
   - `seed` run while the lead's folder already holds the group.
   - A group whose marks are all answered.

   Test: one case for each.
7. **R7. No offer where a spike can't run.** With the register on GitHub issues (`register_on_issues()`), where `spike --begin` refuses, `seed` never stops. It adds one `warnings` line for each unanswered mark, naming the seed and the question and saying that a spike can't run there. Test with `_sdlc_on_issues`.
8. **R8. The build question names what the notes hold.** `start <lead> --for build` gives `spikes`, read by `spike_marks()` from the seed folder's `notes.md`, the file it hashes into `shown`. It has two parts: `findings` (the days) and `unanswered` (each mark's `question` and `settles`).
   - With findings, three things change:
     - The short form gains a `⚠ ` line naming each day and saying the findings are in the design notes shown above.
     - `details` (the long question from `seed_question()`) gains a clause naming each day.
     - The preview's `Design notes:` line names each day.
   - With an unanswered mark, the short form gains a `⚠ ` line holding its question, saying the build goes on without the spike the notes ask for.
   - With neither, `question`, `details` and `preview` are byte for byte what they are today.

   Test: three cases (findings, unanswered, neither). The existing `test_the_seed_question_shows_the_notes` still passes unchanged.
9. **R9. The build skill says the offer and asks nothing new.** `plugins/factory/skills/build/seed.md` S1 says what to do with `spike_offer`:
   - Name each question, what would settle it, and its `command`, run from the main checkout in a session of its own, never this one.
   - Say that `/sdlc-factory:build <ids>` after the spike brings in its findings.
   - Say that replying `go on`, or running `/sdlc-factory:build <ids> --without-spike`, builds without the spike.
   - End the turn before S2, so no intent is drafted and no spec-writer runs.

   On `go on`, S1 runs `seed <ids> --without-spike`. A build whose arguments hold `--without-spike` passes the flag to `seed`. The skill's WAIT count is unchanged at one. No new `Bash` rule is needed, since `factory.py seed *` covers the flag. Check: *checks.md* `## The build skill says the offer`, plus `tests/test_skills.py` as it stands.
10. **R10. A feasibility question stops the filing.** `skills/idea/grill.md` *When it stops* says that a decision needing a spike, whose answer decides whether the idea is worth filing at all, stops the grilling. Nothing is filed. The grilling says so, naming what would settle the decision. The person settles it by trying, in a session of their own, then runs `/sdlc:idea` again with what that showed. Check: *checks.md* `## A feasibility question stops the filing`.
11. **R11. The notes' readers are named.**
    - `spike_marks()` joins `NOTES_CODE`, and `test_nothing_else_names_the_notes` passes. `autopilot.py`, `landing.py`, the board and the retrospective still name no notes.
    - The comment above `SEED_NOTES` and the one above `run_records.FILED_NOTES` say that the factory script reads two fixed shapes in them (the marked line and the spike heading) and nothing else of what they say.
    - `docs/REFERENCE.md`'s notes paragraph (the grilling's kinds of line) and its `/sdlc-factory:build <id> takes it` row, and `plugins/factory/README.md`'s seed paragraph and `/sdlc-factory:spike` bullet, say the mark, the offer and `--without-spike`.

    Check: the test, and *checks.md* `## The docs say the offer`.
12. **R12. `./check.sh` passes.**

## Design

**The mark (core, prose only).** Grilling already files each still-open decision with a recommendation under `## Still open`. This change adds one form for a decision that only an experiment settles: the bullet opens with the fixed tag `(needs a spike: <what would settle it>)`. `skills/idea/SKILL.md`'s template shows it, and `grill.md` says when to use it. In a round, such a decision is put with its recommendation and the tag's words, so the person can still decide it there. Only a decision left open is filed marked. `sdlc.py` never reads the mark. Core writes a line and the factory reads it. This is the same split as the spike's `## From a spike` heading, which the factory writes and the spec-writer reads.

**The reader, `spike_marks(text)` in `factory.py`.** It sits beside `SPIKE_HEADING`, a pure function over one text. It walks the lines, tracking code fences with `FENCE_RE`, as `_spike_heading()` does:
- A line outside a fence whose first non-space characters are `-` or `*` followed by `(needs a spike:` (any case) opens a mark.
- `settles` runs to the parenthesis that balances the tag's own. If none closes on the bullet, the whole rest of the bullet is `settles` and `question` is empty, so a malformed tag still counts and the person still gets an offer.
- `question` is the rest of the bullet, with indented continuation lines joined by single spaces.
- A heading matching `SPIKE_HEADING`, turned into a regex with its `{day}` as a date, records a finding and answers every mark before it since the last level-one heading.
- A level-one heading starts a new seed's notes: every filed notes file opens with `# <id> — <title>`, and `joined_notes()` keeps them in order. So in a group's joined notes, seed B's spike never answers seed A's mark.

Position stands in for time because the spike only appends (`_spike_append()`). A spike section after a mark was always written after the mark was filed.

**`seed` (`cmd_seed()`).** It runs after every refusal it already makes and before its first write:
1. It reads each id's filed notes on its own, through a helper that gives `(id, text)` pairs. `seeds_notes()` is rewritten to return that helper's texts, so its callers see no change.
2. It runs `spike_marks()` over each id's notes and builds `spikes`.
3. The offer applies only when the lead's folder doesn't exist yet. A folder that already holds the group means the person went on before, or built before this change. While that folder stands, `spike --begin` refuses the seed anyway, so offering a spike there would only lead to a refusal.
4. With the register on issues, the marks become warnings (R7), because `_spike_refusals()` refuses every spike there.
5. With the offer, `seed` returns before `_reports()` and `mkdir`, so the spike's check for "a seed folder holds it" stays clear.

`--without-spike` is one new `store_true` argument on the `seed` command.

**`start` (`cmd_seed_start()`).** It already reads `notes` for their path, line count and hash. It now also runs `spike_marks()` on the folder's `notes.md`, which is the text `shown` hashes. So the findings the question names are the ones `open-seed` checks have not changed since (`_shown_refusals()`). The facts reach the question in three places:
- `seed_short()`'s `eye`, as `⚠ ` lines.
- `seed_question()`, as one clause after the setup clause.
- `seed_preview()`, on its `Design notes:` line.

All three read `start["spikes"]`. When `spikes` is empty, none of them changes a byte (R8), and the 499 short form and `show the details` work as they do today.

**`seed.md`.** S1 gains one paragraph after its refusals and warnings, for the `spike_offer` case (R9). The Tier 2 that waits, the hold-only path, the seed's answers and the WAIT are left as they are.

**Edge cases.**
- A group where one seed has an unanswered mark and another has a spike open: `seed` already refuses the open spike (584 R14), so that refusal comes first.
- A mark answered by a spike whose findings were discarded: nothing was appended, so the mark stays unanswered and the offer stays. That is right, because nothing was learned that the spec-writer could read.
- Two spikes on one seed: both days are named.
- Notes with findings but no mark (a spike run unprompted): `start` still names the findings.

## Contracts touched

- **The script never reads what the notes say** (the comment on `SEED_NOTES`, 486 R12, `test_nothing_else_names_the_notes`). **This design changes that contract, and it is the person's decision, not a side effect.** The factory script would read two fixed shapes in the notes, the tagged bullet and the spike heading, and nothing else. The notes stay read in prose by the spec-writer alone. The intent asks for this ("read by the script, so the build never parses prose"). R11 rewrites the comment and lists the reader in `NOTES_CODE`. The board, the retrospective, `landing.py` and `autopilot.py` still never name the notes.
- **Writes before a WAIT, `seed`'s named exception** (`cmd_seed()`). The offer writes less than today: nothing. `--without-spike` writes what `seed` always wrote.
- **The build skill's one WAIT, worded by the script** (`seed_question()`, `seed_short()`, 499). No second WAIT is added. The offer is a statement that ends the turn, and the facts reach the existing question through the script's own wording, never the skill's.
- **A spike is the person's, in a session of its own** (`_spike_refusals()`, the spike skill). The build never starts one. It names the command and ends its turn, and the spike's own refusals are unchanged.
- **Core knows nothing of the factory** (`test_sdlc_loads_nothing_from_plugins`). Core writes a line that `sdlc.py` never reads. `grill.md` names `/sdlc-factory:spike` only as available with the factory enabled, as idea's Step 6 already names `/sdlc-factory:build`.
- **The idea skill's WAIT.** Unchanged: the marked line is part of the notes its preview already shows whole.
- **Narrow `allowed-tools`.** No new command. `factory.py seed *` covers `--without-spike`, and `tests/test_skills.py` checks it.
- **A reader of what an agent writes, built for one shape** (`.sdlc/REVIEW.md`). The tagged bullet is written by a model during grilling. R3's shapes, and R2's pin to the template, are there for this failure class. A malformed tag errs towards offering, never towards dropping the mark silently.
- **Autopilot** never runs a spike and may not name the notes. Neither changes, and autopilot doesn't read the mark.
- **The scripts run on Windows.** The reader is pure text. Its tests are marked `portable`, and `--without-spike` adds no subprocess.

## Alternatives rejected

- **The build starts the spike, or asks whether to, in a second dialog.** Both break the intent's constraints: the spike is its own skill in its own session, and the build has one WAIT.
- **Keep the folder at the offer and let a plain rerun of `/sdlc-factory:build <id>` go on** (the intent's recommendation). While the folder stands, `spike --begin` refuses the seed. So the person told to spike would be refused and have to run `seed --discard` first. Writing nothing at the offer leaves the spike free, and `--without-spike`, or `go on` in the same session, is the explicit way on, with no state kept.
- **Discard the folder at the offer instead.** On a rerun, a folder can hold a draft intent and a paid spec draft, and a discard would lose them. Writing nothing in the first place loses nothing.
- **Let the spec-writer, or the skill, find unsettled questions in the prose.** That is what happens now: a guess, raised again. The intent asks for a fact the script reads.
- **Match a spike to the question it answers by its words.** Findings are free prose. Position, inside one seed's notes, already gives the order, since the spike only appends.
- **Compare a spike's date with the date the line was filed** (the intent's third recommendation). A line carries no filing date. Position gives the same order with nothing added to the line.
- **Read marks only under a `## Still open` heading.** A model varies headings. The tag at a bullet's start, outside a fence, is narrow enough, and a false mark costs one `go on`.
- **The subtraction: drop the *Still open* recommendations, or let the spec-writer try things itself.** The recommendations are what the person reads at filing. The spec-writer has no `Bash` or `Write`, by design (agents that judge don't write), and a spike in its run would be a paid experiment no one approved.
- **Spike an unfiled idea with `/sdlc-factory:spike`.** The spike takes a register id and appends to the filed notes. Making it work before filing is a change to the spike of its own, so the feasibility case stops the filing instead (R10).
- **Have autopilot hold a seed with an unanswered mark.** Autopilot may not read the notes, and it never runs a spike. That would be a change to autopilot's own contract.

## Verification

- `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green. That includes `tests/test_factory_seed.py`, `tests/test_factory_spike.py`, `tests/test_skills.py` and `test_nothing_else_names_the_notes`.
- `uv run --group dev pytest -q tests/test_factory_seed.py -k "spike or marks"`: the new tests for R2–R8 pass.
- `uv run --group dev pytest -q -m portable`: the reader's tests pass on the Windows job's selection.
- `factory.py accept` on the change: each *checks.md* section exits 0.
- The person's, by hand:
  1. Grill an idea with a question that only trying settles, and see the tagged line in the filing preview.
  2. Run `/sdlc-factory:build <id>` and see the offer, with no seed folder made.
  3. Run `/sdlc-factory:spike <id>` in a second session.
  4. Run `/sdlc-factory:build <id>` again and see the question's `⚠ ` line naming the spike's day.
- The person's: `sdlc.py run-cases`, a paid run, if a skill case for idea or build is added or changed.

