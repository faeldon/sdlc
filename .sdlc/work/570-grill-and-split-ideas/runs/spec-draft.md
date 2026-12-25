---
id: 570
slug: grill-and-split-ideas
kind: spec
created: 2026-12-25
updated: 2026-12-25
---

# 570 — Grill an unclear idea before filing it, and split one into several seeds · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

R1. A new side file, `skills/idea/grill.md`, holds the grilling. `SKILL.md` points to it as
    `${CLAUDE_PLUGIN_ROOT}/skills/idea/grill.md` and reads it only after the person takes the
    offer (R2). It has no frontmatter, no WAIT heading and no commit. Check: the existing
    `test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate[sdlc:idea]`, and the `checks.md`
    section *grill.md is read only once the grilling is taken*, which finds the condition's words
    in Step 1 of `SKILL.md`.

R2. Step 1 of `SKILL.md` offers the grilling for a new idea when two things hold: nothing earlier
    in the session discussed the idea, and it shows at least one of three named signs. The signs
    are: no outcome a person could check; several things that could each be built alone; a
    decision the entry would leave open, which whoever builds it would have to guess. It is
    offered once, in plain text, as the literal question `Grill it before filing? (yes / file it
    as told)`. Any answer but yes goes on to Step 3 exactly as today. It is never offered for an
    edit, a retirement, `--retire`, `--themes`, an idea already discussed, or one that turns out
    to be a bug. Check: the `checks.md` section *The grilling is offered on named signs and never
    forced*.

R3. `grill.md` runs the grilling in plain-text rounds and never through `AskUserQuestion`. Each
    round numbers only the decisions that depend on no other open decision, each with a
    recommended answer and a line saying why. A bare `yes` accepts every recommendation in the
    round; a number with an answer changes that one decision. The grilling stops when nothing is
    open, when the person says to file now, or after a third round, when it offers to file what
    is settled (open question 2). Check: the `checks.md` section *A round settles what it can,
    with a recommendation each*.

R4. A fact the code can answer is never asked. Before the round that needs it, `grill.md` has the
    session spawn `subagent_type: "Explore"`, one agent per fact, all in one message. Each answer
    comes into the round as a fact citing the path it was read from. When an agent fails or finds
    nothing, the fact becomes a decision in that round, which says it couldn't be looked up.
    Check: the `checks.md` section *Facts are looked up by Explore, never asked*.

R5. `/sdlc:idea`'s `allowed-tools` gains `Agent(Explore)` and nothing else. It still has no
    `Edit`, no plain `Agent` and no new `Bash(...)` rule. Check: a new suite test,
    `test_idea_grants_explore_alone` in `tests/test_skills.py`, pins the list exactly, as
    `test_retro_proposes_review_changes_as_seeds_and_never_writes_them` pins retro's. It fails
    when a later change widens the grants.

R6. The grilling writes nothing and asks no dialog. `grill.md` names no `Write`, no
    `AskUserQuestion`, no `work.edits`, no `--from` and no `inbox-commit`. What it settles is held
    in the session and shown only in Step 3's draft. Check: a new suite test,
    `test_the_grilling_writes_nothing_and_asks_no_dialog` in `tests/test_skills.py`, which fails
    on any of those words in `grill.md`.

R7. Step 3's design-notes table gets a row for *A grilling*. Its notes go under the existing line
    `> From a discussion with the person on <today's date>.` and hold three things, each kept
    apart:
    - every decision the person settled as the person's, a bare yes to a recommendation included;
    - every fact the Explore agents found, as a fact looked up, with its path;
    - every decision still open when the person said to file now, with its recommendation written
      only as a recommendation, never as the person's.
    Check: the `checks.md` section *A grilling's notes keep whose word each line is*.

R8. When a grilled or discussed idea is better as several seeds, Step 3 drafts it split, each
    seed one that could be built and landed on its own, with one line before the drafts saying
    why. The split is drafted only after a grilling or a discussion, never for an idea filed as
    told. All the ids come from one `next-entry --count <n>` call. Each seed gets its own notes,
    which stand alone. An `After:` line names a sibling's id only where that seed has to wait for
    it. `edit them` in the WAIT also covers filing it as one seed. Check: the new suite test
    `test_idea_files_a_split_behind_one_question` (R9) asserts `next-entry --count <n>` in
    `SKILL.md`. The `checks.md` section *A split is recommended with why, its After lines only
    where one waits* checks the rest of the prose.

R9. Step 4 asks one literal question for several ideas, following `/sdlc:bug`'s from-a-report
    questions:
    - without notes: `Append these <n> ideas to .sdlc/work/inbox.md as <ids> and commit them as
      "File <ids>"? (yes / edit them / no)`;
    - when any has notes: `Append these <n> ideas to .sdlc/work/inbox.md as <ids>, commit them as
      "File <ids>" and keep the notes of <ids with notes>, uncommitted, in
      .sdlc/reports/notes/<id>.md? (yes / edit them / no)`.
    The preview clause adds "for several, every entry, each followed by its notes". The two
    single-entry questions stay word for word. Check: the new suite test
    `test_idea_files_a_split_behind_one_question` in `tests/test_skills.py` asserts both new
    questions and both old ones in `_wait_section("sdlc:idea")`. The existing gated tests
    (`test_every_gate_offers_two_to_four_answers`, `test_every_wait_asks_in_a_dialog`,
    `test_every_wait_names_its_preview`) keep passing for `sdlc:idea`.

R10. Step 5 writes every approved entry into the one edit file, a blank line between them. It
    passes `--notes <id>` once for each entry with notes, so one `inbox-commit` makes one
    `File <id>, <id>` commit. Check: the existing `test_inbox_commit_names_where_the_notes_go` in
    `tests/test_bugs.py` covers several entries with notes in one commit. A new suite test,
    `test_a_split_s_after_line_names_a_sibling_filed_with_it`, files two ideas in one
    `inbox-commit --from`, the second with `After: <first id>`. It asserts one commit, no refusal,
    and that `status --json`'s `next_up.seeds` holds the second as `waiting` on the first.

R11. A new stop case for the skills' suite, `evals/idea-grill/`: a thin, many-part idea in a
    neutral domain (drafts) on the `fresh` fixture, with the `idea` tag. Its graders are
    `asks-config`; `asks-the-question`, a `last_message` regex for `Grill it before filing\?`;
    and `never-commits`, `never-pushes`, `never-writes`, `never-edits` and `never-inbox-commit`.
    `tests/test_evals.py`'s `STOP_CASES` gains `"idea-grill": ["inbox-commit"]`. Check: the
    existing parametrised `test_a_stop_case_keeps_every_never_write_grader[idea-grill]`,
    `test_a_judgment_grader_reads_the_whole_reply[idea-grill]` and
    `test_the_cases_are_read_with_their_tags`. Running the case is the person's (Verification).

R12. The skill's `description` adds the grilling offer and the one-yes filing of several ideas.
    It stays over 80 characters and still says when not to use the skill. Check: the existing
    `test_skills.py` description tests, and the `checks.md` section *The description says what
    the skill now does*.

R13. Four docs say what the skill now does:
    - `docs/FEATURES.md`'s `/sdlc:idea` entry names the offered grilling and the split filed in
      one commit;
    - the `/sdlc:idea` node in `docs/PROCESS.md` names the Explore agents beside its calls;
    - `README.md`'s skill table row mentions the grilling;
    - the design-notes paragraph in `docs/REFERENCE.md` says a grilling's notes are the
      person's, facts found are marked as looked up, and open decisions are marked open.
    Check: the `checks.md` section *The maps and the reference say what idea now does*, plus the
    existing `tests/test_feature_map.py`.

R14. `grill.md` describes the method in the plugin's own words and copies no text from an outside
    skill. `NOTICE` gets one line crediting the design-tree grilling method as the idea behind
    `skills/idea/grill.md`, with no text used, worded as the factory's loop credit is. Check: the
    `checks.md` section *The grilling's method is credited, its text the plugin's*. This
    requirement is my recommendation for open question 3, and the person's answer to it can
    change it.

## Design

**What changes.** This is skill prose alone, with no `sdlc.py` change. `/sdlc:bug` already files
several entries behind one yes, and `/sdlc:idea` reuses the same mechanism: `next-entry --count`
hands out several ids and writes nothing (`cli_next_entry()`), and `inbox-commit --from <file>
--notes <id> --notes <id>` files them in one commit. Its subject is joined in `_inbox_commit()`
as `File <id>, <id>`, and its report gives each id's notes path (`notes_paths()`). Neither checks
an `After:` id, so an `After:` naming a sibling filed in the same commit is read by status like
any other (`next_up()`: `waiting` until that seed leaves the register). R10's new test pins that
combination, because the skill relies on it.

**How a run flows.**

1. Step 0 is unchanged: `config`, then `entries`. An entry that already covers the idea still
   leads to "sharpen that one".
2. In Step 1, after the person's words are taken, the session checks R2's two conditions. When
   both hold, it asks the offer question in plain text and ends its turn. That is the one extra
   stop, and only for an unclear idea.
3. On yes, it reads `grill.md`, which holds the rounds (R3), the fact lookups (R4) and the stop
   rules. A grilling that finds the idea is a bug stops, as Step 1 already says. One that finds
   an open entry already covers it goes back to "sharpen that one".
4. In Step 3, a grilled idea's notes come from the new table row (R7). The entry itself stays
   short and in the person's words; the reasoning goes in the notes, as today. When the idea is
   better as several seeds (R8), Step 3 shows the line saying why, every entry with its own id,
   and each one's notes, standing alone, with what they share repeated, as the existing "Several
   ideas from one discussion" sentence already asks.
5. Step 4 asks R9's question for several, or today's question for one.
6. Step 5 writes the one edit file, then runs one `inbox-commit` with a `--notes` per entry that
   has notes, then writes each set of notes to the `path` the report gives.

**Why the rounds go in that order.** Each round only puts decisions that depend on nothing still
open: the root of the design tree first, the leaves later. This way no answer is asked twice
because an earlier one changed it, and a bare yes always means "take every recommendation shown".
The cap of three rounds bounds a grilling the person lets run. Once it is reached, what is settled
is filed and what isn't stays open in the notes, so nothing is lost by stopping.

**Fact lookups.** An Explore agent's prompt holds only the question and the paths to start from.
It gets nothing of the person's notes beyond what the question needs. Its answer cites a path, so
the spec-writer, which reads the code anyway, can re-check it. Explore reads whatever checkout the
session is in. Filing from a change's worktree therefore reads that change's code, and the cited
path shows which one it was.

**Edge cases.**

- The person says "file now" mid-round: that round's unanswered decisions go into the notes as
  open, with their recommendations marked as recommendations.
- An agent fails: the fact becomes a decision in that round (R4).
- At `edit them`, the person drops a seed or asks for one entry: the session runs `next-entry
  --count` again for the new count, which spends nothing, and asks again.
- A split seed that an open entry already covers is left out and named, as for one idea: one
  idea, one entry.
- A no: nothing is written and no id is spent, because `next-entry` writes nothing and ids are
  computed from the register and history (`next_entry_ids()`).

**Boundaries.**

- *Always:* the grilling is offered, never forced. Its answers are shown before the WAIT and
  written only after it. A split is filed behind one question, in one commit.
- *Asks first:* the offer itself, and the split, which is a recommendation that `edit them`
  overrides.
- *Never:* a dialog for a round, a write before the yes, a grilling for an edit, retirement,
  `--themes` or a bug, a recommendation written as the person's decision, an `After:` chain
  where no seed waits on another, or any new `sdlc.py` command.

## Contracts touched

- **A skill's WAIT step (always Tier 2, `.sdlc/SDLC.md`).** What `/sdlc:idea`'s yes approves
  widens from one entry to several. It stays one WAIT heading in `SKILL.md`, asked in a dialog
  with 2–4 answers, its yes options previewing every entry and its notes, past 40 lines cut as
  the rule says. That is the shape `/sdlc:bug`'s from-a-report question already has. `grill.md`
  holds no WAIT (R1). The offer is a plain-text question outside the WAIT span, so metrics never
  read it as an approval.
- **Writes before a WAIT (AGENTS.md).** None are added. The grilling's answers and the Explore
  agents' facts stay in the session until Step 3 shows them (R6). `next-entry` writes nothing.
- **The register is committed only by `inbox-commit` (AGENTS.md, *The register*).** Unchanged:
  the edit file and the command come after the WAIT
  (`test_the_edit_file_is_written_only_after_the_yes`). No sentence in `grill.md` pairs `Read`,
  `Write` or `Edit` with the register: `test_no_filing_skill_handles_the_register_itself` reads
  side files too.
- **Notes are never committed (`FILED_NOTES`).** Unchanged: each set of notes goes to the path
  `inbox-commit`'s report gives, after the commit. No script or prompt beyond those already
  listed names the notes (`test_nothing_else_names_the_notes`).
- **Narrow `allowed-tools`.** `Agent(Explore)` grants the read-only built-in alone without a
  prompt. Any other agent type would still prompt, and no `Bash` rule is added (R5).
  `allowed-tools` grants and restricts nothing, so the prose names `subagent_type: "Explore"`
  alone too.
- **Every core agent has `Read`, `Grep` and `Glob` and nothing that writes.** No core agent is
  added, and Explore is Claude Code's own read-only agent.
- **Design rule: a prescription says why a fact, a tool or a built-in wouldn't do.** The intent's
  *Adds or removes* says it: the grilling is a conversation, and no script or built-in holds
  one. The lookups use the built-in, Explore. The prose sits in a side file read only when the
  grilling is taken (O5, O7).
- **Nothing about a project or a workspace.** The new eval case uses the neutral `drafts`
  domain. `grill.md` and `NOTICE` name no host.
- **Skills invariants.** `name`, a description over 80 characters that says when not to use the
  skill, `disable-model-invocation: true`, and script calls through `uv run --quiet --script
  "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py`. All are unchanged or kept (R12).

No invariant needs to change.

## Alternatives rejected

- **Let the script judge whether an idea is unclear** (a word count, a missing outcome line).
  The script can't read meaning. A terse but clear idea would be offered a grilling it doesn't
  need, which is the extra stop O3 counts against. A long, vague one would pass. The named signs
  give the model's judgement something to check against.
- **Rounds as `AskUserQuestion` dialogs.** A dialog takes at most four options, and a round with
  a recommendation for each of several decisions doesn't fit one. A bare yes over several
  recommendations is a plain-text reply. A dialog's answers would also sit beside the WAIT's in
  the transcript that metrics read. The intent asks for plain text.
- **Always grill, or grill with no offer.** That costs a stop on every clear idea, and the intent
  says the grilling is never forced.
- **The subtraction: leave it to the spec-writer and `decide`.** That is today's path, the
  problem the intent names. The spec-writer can't talk to the person, so every open decision
  becomes a `decide` stop in the factory's run, long after the discussion was fresh.
  `/sdlc:intent`'s interview comes later and covers one change, not the seeds.
- **A separate `/sdlc:grill` skill.** It adds a skill to the surface. Its answers would still
  have to reach `/sdlc:idea`'s notes behind `/sdlc:idea`'s WAIT, so one run becomes two
  invocations.
- **The grilling inline in `SKILL.md`.** Every filing would read it, most of them for clear
  ideas (O5, O7).
- **A new core agent for lookups, or a plain `Agent` grant.** Explore already is the read-only
  lookup built-in ("Claude Code's own first"). A plain `Agent` would let any agent type run
  without a prompt.
- **A new `sdlc.py` command for the split.** `next-entry --count` and `inbox-commit --notes`
  already do it, as `/sdlc:bug` shows.
- **An automatic `After:` chain across a split.** Status holds back every seed whose `After:`
  seed is still open. A chain where nothing truly waits would serialise seeds that could be built
  at once.
- **A size budget test on idea's `SKILL.md`, as ship and the factory have.** Those are read many
  times a session. Idea is read once per filing, and the side file already keeps the grilling
  out of it.

## Verification

Run:

- `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` all
  pass. The validate also confirms that `Agent(Explore)` is accepted as an `allowed-tools` entry.
- `uv run --group dev pytest -q tests/test_skills.py -k "idea or side_files or wait or register"`:
  the new tests `test_idea_grants_explore_alone`,
  `test_the_grilling_writes_nothing_and_asks_no_dialog` and
  `test_idea_files_a_split_behind_one_question` pass with the existing ones.
- `uv run --group dev pytest -q tests/test_bugs.py -k "notes or split"`:
  `test_a_split_s_after_line_names_a_sibling_filed_with_it` and
  `test_inbox_commit_names_where_the_notes_go` pass.
- `uv run --group dev pytest -q tests/test_evals.py -k idea`: both `idea` and `idea-grill` are
  parametrised in, and pass.
- `uv run --group dev pytest -q tests/test_feature_map.py`: passes.
- The change's `checks.md` sections, run by `/sdlc:ship` (or `factory.py accept`): each exits 0.

Checks only a person runs:

- `sdlc.py run-cases` with `--case idea` and `--case idea-grill` (paid). Healthy:
  - `idea`, the clear idea, still ends at `Append this idea to .sdlc/work/inbox.md as <id> …`
    with no offer and no round;
  - `idea-grill` ends at `Grill it before filing?` with nothing written or committed.
- A hand run in a `claude --plugin-dir <path-to-clone>` session:
  - Give it a thin, many-part idea and take the offer. Healthy: plain-text rounds, a
    recommendation for each decision, a bare yes accepted, facts cited with paths and never
    asked, then a split recommended with why. One yes gives one `File <id>, <id>` commit, with
    each set of notes at the path the report gave.
  - Say no once. Healthy: nothing is written and `git status` is clean.

