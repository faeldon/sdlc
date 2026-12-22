---
id: 531
slug: instruct-skill
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 531 — An instruct skill records the person's queue instructions behind one question · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Unless a requirement says otherwise, its check is a test in `tests/test_skills.py`. "The skill" is
`plugins/factory/skills/instruct/SKILL.md`.

**The skill and its question**

R1. `/sdlc-factory:instruct` exists as a writing skill with one WAIT. It is listed in `GATED`,
`READS_CONFIG` (no keys), `PREVIEW_NAMES` and `test_skills_were_found`, and every parametrized skill
test passes on it: frontmatter, one WAIT heading, the dialog's fixed sentences, two to four answers,
a preview clause, and commands and rules in step.

R2. Its `allowed-tools` are exactly `Read`, `Write`, `AskUserQuestion`, and the `Bash(...)` rules for
`factory.py config *` and `factory.py instruct *`. A new test fails on any other entry, so the skill
can never run `hold` or `tell`.

R3. Nothing is written before the yes. A new test fails if any text before the WAIT heading tells the
skill to `Write`, or holds a bash command running `instruct` with anything but `--list`.

R4. For a new line, the yes options' preview is the line exactly as it will be recorded, holding
`name`, `words`, `rank`, `names`, `check` and, for a clarified text, `clarified from`. A part with
nothing in it is shown as `none`. `PREVIEW_NAMES` pins `the line exactly as it will be recorded`, and
a new test fails if one of the six labels is missing from the skill.

R5. The WAIT asks these four questions and no other, pinned word for word by a new test:

- `Record this instruction as shown? (yes / edit it / no)`
- `Record this instruction, clarified or in your own words? (yes, clarified / yes, my own words / edit it / no)`
- `Change <S<n>> as shown? (yes / edit it / no)`
- `Close <S<n>> as shown? (yes / no)`

`edit it` changes any part and asks again. The same test fails if the skill doesn't say so.

R6. After a yes, the skill writes every file the command reads, leaving empty each one the preview
showed as `none`, so a file left by an earlier run is never recorded unseen. For a new line these are
`instruction.md`, `instruction-check.md`, `instruction-name.md` and `instruction-from.md`, under the
main checkout's `.sdlc/reports/`. For a change they are the check and name files. A new test fails if
the step after the WAIT doesn't name all four paths and this rule. A new test in
`tests/test_supervisor.py` runs `instruct` and `instruct --set` with the other files empty, and fails
if an empty file sets a field or causes a refusal.

R7. The skill's bash blocks run `instruct` with `--rank`/`--names`, with `--clarified`, with `--set`,
with `--close` and with `--list`. No block carries the person's words, a name or how-to-check words.
A new test fails on a missing form, or on a placeholder other than `<n>`, `<ids>` and `<S<n>>`.

R8. With no words, the skill lists the open lines, ranked first, and stops with no question and no
write. A new test fails if the listing step doesn't say it stops there.

R9. When an instruction's effect belongs to a hold, a direction or a seed's `After:` line, the skill
names that step (`hold`, `tell`, or the register's skills) and has it recorded first. It says the
ledger line alone stops nothing. A new test fails if the section naming the three is missing.

**One place for the rules**

R10. No skill but `instruct`, side files included, runs `instruct` with anything but `--list` or names
an `instruction*.md` file under `.sdlc/reports/`. `words.md`'s *Words about the queue* points to
`${CLAUDE_PLUGIN_ROOT}/skills/instruct/SKILL.md`, to be read whole and followed in place, and keeps
only the `--list` read. A new test fails on a second copy of the commands or on a missing pointer.

R11. Build's `SKILL.md` stays within its 51,000-byte budget, unraised
(`test_the_factory_build_and_land_skills_stay_under_their_budgets`).

**The board and the maps**

R12. The board's panel is headed `Your instructions · <count>`, and the region's `aria-label` is
`Your instructions`. `test_the_focus_panel_shows_a_row_a_line` and `test_the_bands_keep_their_place`
in `tests/test_board.py` assert the two, and fail on the old title. The rows are unchanged.

R13. `docs/FEATURES.md` has an entry for the skill, and `docs/PROCESS.md` has its node and its
`WAIT:` node (`tests/test_feature_map.py`). `SKILL_RUNS` in `scripts/retro.py` classes it `outside`
(`tests/test_surface.py`).

R14. The prose follows the change. The `checks.md` section *The docs name the skill and the panel*
exits 0 only when:

- `AGENTS.md`'s list of the factory's writing skills holds `instruct`;
- `plugins/factory/README.md` and `docs/REFERENCE.md` name `/sdlc-factory:instruct`;
- `plugins/factory/prompts/orienting.md`'s *How to check* names the skill and no longer names
  *Words about the queue*;
- no `Focus priorities` is left in those files or in `scripts/board.html`, read with lines joined,
  since `docs/REFERENCE.md` wraps the phrase across two.

R15. The ledger's behaviour doesn't change: every existing test in `tests/test_supervisor.py` and
`tests/test_status.py` passes unedited.

## Design

**The skill.** `plugins/factory/skills/instruct/SKILL.md` has no side file. Its steps:

- **Step 0, read.** Run `factory.py config && factory.py instruct --list`. `config` gives no key the
  skill reads; it runs so that a broken `.sdlc/factory.toml` is said first, as in `decide`. With no
  words, show the open lines and any `problems`, and stop. A `stale` line is named with the command
  that closes it, `/sdlc-factory:instruct --close S<n>`.
- **Step 1, draft.** Decide what the words ask for, then draft it.
  - `--rank S<n> <n|none>` and `--close S<n>` are read first. Words that name an open line and ask to
    rename it, re-rank it, check it differently or end it are a change to that line. Anything else is
    a new line. If it could be either, ask.
  - For a new line, draft a one-line name, and how-to-check words from what the repo already has (a
    command, a file, a count `status` gives), or none. Take a rank only when the person gave one, and
    the change numbers and seed ids their words name.
  - When the words lean on what a later session can't see, offer a clarified text beside them.
  - When another open line already holds the rank given, say so. No other line is moved.
- **Step 2, WAIT.** One of R5's four questions, one ledger line to a question. The preview of a new
  line is:

  ```
  name: Land 527 alone
  words: land 527 alone first
  rank: 1
  names: 527
  check: `sdlc.py status` lists no other change landing with 527
  clarified from: none
  ```

  The preview of a change is the line's id and name, then each changed part as `<old> → <new>`. The
  preview of a close is the line as it stands.
- **Step 3, write and report.** Write the files (R6), run the one command, and say back exactly what
  the script reports, the new `S<n>` included. A refusal is reported and nothing is retried.

**The id.** The preview shows no `S<n>` for a new line. `append_instruction()` gives the number under
the ledger's lock, counting closed lines, which `--list` leaves out, so a number shown beforehand
could be wrong. Step 3 reports it.

**A leftover file.** `cmd_instruct()` reads the check and name files whenever they exist, so one left
by a run that stopped would be recorded without being shown. R6's empty files close that gap with no
script change: `check or None`, `name or None` and `_instruction_from()` already read an empty file as
none, and `cmd_instruct_set()` skips one.

**A hold or a direction.** In a session running the build skill, the supervisor records it first under
that skill's own rules (`hold.md`, *Words for a running change*), then asks this skill's question. In
any other session, the skill names the step and stops, until the person says it is done or asks for
the line alone. For a hold, the step is `/sdlc-factory:build <NNN>`, whose question offers it. For a
direction, it is the session building the change. When no such step carries the effect (*hold 530
until we've read 527's design*), the line is recorded as it is.

**Plain words.** The person never has to retype anything. `disable-model-invocation` keeps the
supervisor from starting the skill, so `words.md` has it `Read` the file and follow it from Step 0.
Build's `allowed-tools` already hold every tool and command that needs. The `--list` block that stays
in `words.md` keeps build's `instruct *` rule in use.

**The board.** Three strings change in `scripts/board.html`: the heading in `instructionsBand()`, the
region's `aria-label`, and the comments that call the panel the focus. The `focus-panel` and
`focus-head` class names stay.

**Docs.** The README's *Your instructions about the queue* leads with the command and says plain words
follow the same rules. `docs/REFERENCE.md`'s *Instructions about the queue* says the skill writes the
files. The comment above `INSTRUCTION_FILE` in `factory.py` names the instruct skill in place of
build's; no code in that file changes.

**Boundaries.**

- Always: ask before every write, and report what the script says it wrote.
- Ask first: whether words are a new line or a change to one, when unclear.
- Never: propose a rank unasked, close a line the person didn't say is done, edit the ledger, or
  hold, start or stop a run.

## Contracts touched

- **A writing skill has exactly one WAIT, asked in a dialog with a preview.** Kept. The skill has one
  WAIT heading, with four question forms under it, as `/sdlc:idea` and `/sdlc:bug` have.
- **Writes before a WAIT are the named exceptions.** Kept, and none is added. The files are written
  after the yes. Today's `words.md` never asked, so this closes a gap.
- **Narrow `allowed-tools`.** Kept. `instruct *` lets a command that writes run without a permission
  prompt, which this repo treats as Tier 2. Build and land already hold the same rule, and here it
  runs behind the WAIT.
- **`instruct` is the person's write, refused in an agent's session.** Unchanged:
  `_agent_refusal()` still guards `instruct`, `--set` and `--close`.
- **Core never runs `factory.py`.** Kept. The skill is the factory's, and the board and `status` read
  the ledger as before.
- **The ledger's format.** Unchanged. No key, row kind or refusal is added.
- **`AGENTS.md`'s limits.** The edit is one word in the skills invariant, outside *Architecture*,
  within 100 columns.

No invariant needs to change.

## Alternatives rejected

- **A core skill, `/sdlc:instruct`.** The ledger, `hold` and `tell` are `factory.py`'s, which core
  never runs. It would cross that boundary or need a second ledger.
- **Changing only what's underneath: a question added to `words.md`, and no skill.** It would fix the
  unasked wording, but the person would still find nothing in the `/` menu.
- **Keeping the rules in both places.** They would drift, and the drift would decide how a line is
  judged.
- **Pointing the person to the command when they say an instruction in plain words.** It makes them
  retype what they just said.
- **Making the skill a side file of build.** A side file can't be typed as a command or hold a WAIT.
- **An `instruct --preview` in the script, or removing leftover files there.** Either would be sturdier
  than prose, and a preview could show the `S<n>`. The intent keeps `factory.py` as it is, and the
  empty files are enough.
- **Splitting the board's panel into *Focus priorities* and *Standing*.** Offered and turned down: the
  person asked for the retitle. A ranked row already shows its `#<rank>` and comes first.
- **Letting the skill run `hold` or `tell`.** That would be a second route to each, past the question
  and checks each already has.

## Verification

- `uv run --group dev pytest -q tests/test_skills.py tests/test_supervisor.py tests/test_status.py
  tests/test_board.py tests/test_feature_map.py tests/test_surface.py tests/test_factory_docs.py`:
  all pass.
- `./check.sh`: green, `claude plugin validate --strict` included.
- The `checks.md` section in R14 exits 0.

By the person, in a session started with `claude --plugin-dir <worktree>/plugins/factory`, along with
the `sdlc` of the same version:

- `/sdlc-factory:instruct land 527 alone first` shows the preview and asks. `no` leaves
  `instruct --list` as it was, and `yes` adds one line matching the preview.
- `/sdlc-factory:instruct` lists the lines and asks nothing. `--rank` and `--close` each ask first.
- Told *land 527 alone first* in plain words, a supervisor session asks the same question in place.
- The board shows *Your instructions* above the Machine strip.

