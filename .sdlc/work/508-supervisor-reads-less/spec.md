---
id: 508
slug: supervisor-reads-less
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 508 — The supervisor reads less: a new order of picks, orienting.md printed by its hook, and build and land split into a core and side files · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

The `checks.md` sections named below compare against the change's fork point,
`git merge-base HEAD main`, so they read the skills as they were before this change.

R1. `plugins/factory/skills/build/` holds `SKILL.md` and exactly seven side files: `seed.md`,
`patch-round.md`, `hold.md`, `rerun.md`, `park.md`, `answers.md` and `words.md`. Each holds the
text **Design** assigns it, moved whole. `SKILL.md` names each one in a sentence that states the
condition for reading it, with the words "read `<file>`". `tests/test_skills.py`'s
`test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate` checks, unchanged, that each one is
named and holds no frontmatter, WAIT, commit or `sdlc.py ship`. The `checks.md` section *Build's
side files* checks that the set of files is exactly these seven and that `SKILL.md` holds each
pointer sentence as the plan words it.

R2. `plugins/factory/skills/land/` holds `SKILL.md` and exactly two side files, `cases.md` and
`resume.md`, each named the same way, with the text **Design** assigns it. Checks: the same
existing test, and the `checks.md` section *Land's side files*.

R3. Each of the two `SKILL.md` files says once, before its first pointer, where its side files
are (`${CLAUDE_PLUGIN_ROOT}/skills/<skill>/<file>`). It also says that a side file is `Read` whole
when its condition holds, before the step the condition names, that what it says is part of the
skill, and that a file read before a context summary is read again when its condition holds after
the summary. Check: `checks.md` *Side files are read whole*, which greps both `SKILL.md` files for
the sentence.

R4. Each skill's WAIT section stays in its `SKILL.md` (build's `## Step 2 — WAIT for explicit
approval`, land's `## Step 2 — WAIT for explicit approval`). After whitespace is squeezed, each
section equals the fork point's version once a listed set of (old, new) cross-reference rewrites
is applied, each rewrite naming the side file a section moved to. Check: `checks.md` *The WAITs
are unchanged*, which holds the pairs, applies them to the fork point's text and compares.

R5. The frontmatter of both `SKILL.md` files is byte for byte the fork point's: `name`,
`description`, `argument-hint`, `allowed-tools` and `disable-model-invocation`. Check: `checks.md`
*Frontmatter unchanged*.

R6. Every command in a fenced `bash` block of the fork point's build and land `SKILL.md` appears,
byte for byte, in exactly one of that skill's files now (`SKILL.md` or a side file), and the
skill's files hold no command the fork point's didn't. Check: `checks.md` *Every command said
once*. It extracts the commands the way `tests/test_skills.py`'s `_block_commands()` does. The
existing `test_every_command_a_skill_runs_has_a_rule` and `test_every_rule_is_for_a_command_the_skill_runs`,
which already read the side files through `_skill_text()`, pass unchanged.

R7. Every step `loop_state()` can name keeps its own `- **`<step>`**` bullet in build's
`SKILL.md`. A step whose body moved (`parked`, `move`, `amend`, `upgrade`, `spec`) keeps a
one-line bullet naming the side file that holds it. Check: the existing
`test_the_build_skill_handles_every_step_verdicts_names`, unchanged.

R8. A new suite test, `test_the_factory_build_and_land_skills_stay_under_their_budgets` in
`tests/test_skills.py`, fails when build's `SKILL.md` grows past its ceiling in bytes or land's
grows past its own. The plan sets each ceiling from the size the split leaves, rounded up to the
next 500 bytes, never above 45,000 for build or 31,000 for land. The test's docstring records the
fork point's sizes.

R9. Every existing test that reads build's or land's `SKILL.md` and asserts text this change
moves now reads the skill whole (its `SKILL.md` and side files, as `_skill_text()` joins them) or
reads the side file the text moved to. No assertion is removed or weakened. These are
`tests/test_factory_docs.py`, `test_factory_loop.py`, `test_factory_seed.py`, `test_holding.py`,
`test_land.py`, `test_factory_decisions.py` and `test_skills.py`, the last only where the text it
asserts has moved. Checks: `./check.sh`, and `checks.md` *No assertion lost*, which fails if any
file under `tests/` has fewer `assert` statements than it had at the fork point.

R10. `retro`'s `prose` gains `factory_skills`, which has the same shape as `skills` (`lines`,
`bytes`, `est_tokens`, `commands`, `script_calls` counting `scripts/factory.py` calls, and
`branches` for side files), one entry per folder under the factory's `skills/`. It is present
only when `_factory_in_play(home)` is true. `prose.skills` is left exactly as it is. Check: a new
test in `tests/test_retro.py` that fails if `factory_skills` is missing in the plugin's own repo,
if build's `branches` aren't its seven side files, if build's `bytes` isn't its `SKILL.md`'s size,
or if the key appears where the factory isn't in play. The existing
`test_prose_counts_each_of_the_plugins_skills` passes unchanged.

R11. `plugins/factory/prompts/orienting.md`'s *The order of picks* has four groups in this order:
**To unblock**, **To finish**, **To start** and **For upkeep**. Under them are ten numbered picks,
in order, as the intent's Outcome lists them:
1. The pipeline is broken.
2. A running change waits on the person, a drafted spec or build question awaiting its yes
   included.
3. Land what is ready.
4. A step only the person can run after a landing.
5. A high bug.
6. The ranked instructions, highest first, outside work the person named included.
7. Other bugs, then keeping the lanes full.
8. Landed work not on the remote, or a release that is due.
9. A retrospective that is due, or emptied milestones.
10. Grooming the register, only proposed, each edit through `/sdlc:idea`'s or `/sdlc:bug`'s yes.

It also states its four rules:
- Ranked instructions order the items within every rank and never lift one into a higher rank.
- A standing instruction may change a pick at any rank.
- Before the person leaves, whatever would need them in the next hours goes first, in one dialog
  where it can.
- Findings and version notes are said once and are never a pick.

Check: `checks.md` *The order of picks*. It checks the four group names in order, exactly ten
numbered items with each pick's lead words, each rule's key phrase, and that "a finding" is in no
numbered pick.

R12. `orienting.md` loses what repeats the build skill, and nothing else changes in meaning:
- It has no `### Recording instructions` section.
- *How to check* keeps only what the build skill doesn't say: that the supervisor follows the
  how-to-check words at each update, and that nothing guards what they name. In place of the
  rest, it points to `skills/build/words.md`'s *Words about the queue*.
- The fenced example update ("One possible rendering, not a template") is gone, and *The update*
  is otherwise word for word the fork point's.
- *Status is one input* says the pick follows *The order of picks* rather than putting the ranked
  instructions first.
- The opening note and *After a summary* say the factory's hook prints this file after a context
  summary, so no `Read` is needed then.

Check: `checks.md` *orienting.md trimmed*.

R13. Outside an agent's session, `factory.py instruct --hook` prints a first line naming
`orienting.md`'s path in the running plugin, as
`After a context summary, the factory's <path> again, whole:`. Next comes the file's text exactly
as `read_text(encoding="utf-8")` gives it, then, inside git, the open-instruction lines as today
(`Your open instructions, ranked first:` or `No open instructions.`, each line, each problem).
Outside git it prints the first line and the text alone. In an agent's session it prints nothing.
It exits 0, writes nothing to the git common dir and opens no lock. Its output contains no "read
… again" pointer. Check: `tests/test_supervisor.py`'s hook test, rewritten as
`test_the_hook_prints_orienting_and_is_silent_in_an_agents_session`. It fails if the text is
missing or isn't whole, if the instructions come before it, or if any of today's other promises
breaks.

R14. When `orienting.md` can't be read (missing, an `OSError`, or bad UTF-8), the hook prints
today's line `After a context summary, read <path> again.` with
`- problem: couldn't read <path>: <error>` under it, then the instructions as usual, and exits 0.
Check: a case in the same test with `PROMPTS_DIR` pointed at a folder that lacks the file.

R15. Build's *Keep the person oriented* paragraph and land's Step 0 both say to `Read`
`orienting.md` at the session's first build or landing, and that after a context summary the
factory's hook prints it, so no `Read` is needed then. Neither says the hook "names" the file.
Check: `checks.md` *The skills say the hook prints it*.

R16. No doc still says the hook only names or points to `orienting.md`. These must say that it
prints the file, then the open instructions:
- `AGENTS.md`'s factory paragraph
- `plugins/factory/README.md`'s *The supervisor keeps you oriented*
- `docs/REFERENCE.md`'s instructions paragraph
- `docs/FEATURES.md`'s `orienting` entry
- `plugins/factory/hooks/hooks.json`'s `description`
- the comment on `SESSION_PROMPTS` and `cmd_instruct_hook()`'s docstring in `factory.py`
- the docstring of `tests/test_skills.py`'s `test_the_factory_has_one_hook_after_a_summary`

`skills/retro/SKILL.md`'s `prose` line and `docs/REFERENCE.md`'s retro `prose` sentence also
name `factory_skills`. Checks: `checks.md` *No doc says the hook points*, which greps for
"points the session back", "prints the path of `prompts/orienting.md`" and "when the factory's
hook names it", and `test_the_factory_has_one_hook_after_a_summary`, whose assertions are
unchanged.

R17. `./check.sh` passes: ruff, the format check, pytest and `claude plugin validate --strict`.
R18. `plugins/factory/prompts/orienting.md`'s *The order of picks* states four rules for conversations with the person, beside its four rules and outside R12's "nothing else changes in meaning". (a) The person's current conversation comes first, outside the ranks: the picks order only what the supervisor proposes when nothing is asked. (b) A design conversation still open (a seed, intent, spec answer or list being worked out with the person that waits on their word) is part of pick 2, and each update's *Next for you* names it until the supervisor judges it resolved. (c) A thread with nothing drafted is no pick, and the supervisor offers to file it as a seed. (d) What a conversation settles is written down as soon as it is settled, in the seed's draft folder (its `notes.md`) or proposed for its register entry through `/sdlc:idea`. Check: a `checks.md` section, *The rules for conversations*, that finds each rule's key phrase in the section and pick 2 naming the open design conversation. (added by D2)

## Design

**Assumptions, checked in the code.**
- Claude Code loads a skill's `SKILL.md` whole and reads a side file only when the skill tells
  the session to `Read` it. The tests already allow side files: `_side_files()` and `_skill_text()`
  in `tests/test_skills.py`, and the `intent`, `ship`, `setup` and `retro` skills use them.
- `allowed-tools` lives only in `SKILL.md`'s frontmatter and covers commands written in side
  files, since the rule tests read `_skill_text()`.
- The factory's hook already runs only `factory.py instruct --hook`. `factory.py`'s `main()` calls
  `_utf8_streams()`, so printing a UTF-8 file is safe on Windows.
- `retro`'s `prose_metrics()` today globs only `sdlc.PLUGIN_DIR / "skills"`, so the factory's build
  and land don't show in `prose` at all. R10 adds them, because the intent measures the change
  there.
- No agent reads either skill or `orienting.md`: `SESSION_PROMPTS` is never sent.
- Sizes from the intent: build's `SKILL.md` is about 90.4 KB (~22.6k tokens) and land's about
  38.8 KB (~9.7k).

**The split rule.** Text moves to a side file only when a condition the supervisor can read
decides whether it applies. Each condition is a field of `start`, `verdicts`, `train` or the
loop's JSON, a shape of the arguments, or a kind of words the person gives. Text every run needs
stays. A branch's text moves whole, with its commands, and only its cross-references are reworded
("above" or "Step 3's hold" become the side file's name). The WAIT sections stay whole in
`SKILL.md`, because they say what each answer approves (R4). Answers that only some runs offer,
such as the hold's answers or `yes, on Fable`, therefore stay in Step 2. Only how those runs
start and proceed moves.

**Build: what stays in `SKILL.md`.**
- The opening paragraphs, with *Keep the person oriented* reworded per R15 and *Given register
  ids* turned into the `seed.md` pointer.
- Step 0's common path: `config` and `start`, the run's shape, the UI reviewers, depth, the gate,
  `start`'s fields and refusals, *What the change waits on* up to the `hold` object, and `fresh`.
- Step 1: the change first, the design notes, the spec draft and `--recheck`, and what the run
  writes.
- Step 2, whole.
- Step 3's common path: `write-spec` and the stages, the sentence on every `agent` call's
  background and JSON (today at the end of the reask paragraph; it stays), the sweep, and the loop
  (`build`, snapshot, `decisions` and `verdicts`).
- The tell-once part of *Findings*, and the `build`, `gate`, `fix`, `decide` (asking, recording,
  `decided`, "never answer a decision yourself"), `direct`, `review`, `arbitrate`, `rework`,
  `approve`, `precheck`, `handback`, `done` and `stop` bullets, with `mend` and the `reask` and
  `hand` ways.
- Step 4 and *Out of scope*.

**Build's side files.** Each entry gives the file, the condition that reads it, and what moves
into it.
- `seed.md`. Condition: the arguments are one or more register ids (`YYYY-MM-DD-N`). Holds: *A
  seed — opened and built behind the one question* whole (S1 to S4, its design notes, *The seed's
  answers* and the `seed --discard` no), and Step 3's *For a seed, first open the change* with
  `open-seed`.
- `patch-round.md`. Condition: `start` gives `patch`. Holds: *A patch round* whole. Step 0's
  restart paragraph keeps one sentence pointing here. The name avoids confusion with the agent
  prompt `prompts/patch.md`.
- `hold.md`. Condition: `start` gives a `hold`, or a `released` that isn't null, or the person
  answers `hold.answer` or `hold.plain`. Holds:
  - Step 0's `hold` object, from "A change no builder has started" to "Show each wait with its
    measure".
  - *A hold whose yes approved the run*, with `hold --release && fresh`.
  - Step 3's *On the hold's answer* through the `hold --wait` paragraph.
- `rerun.md`. Condition: `start` gives `restart`, `upgraded`, `reask` or `fable`, or
  `--model fable` is among the arguments. Holds:
  - Step 0's *Fable, on the person's word alone*, *An escalated change can go back to the factory*
    (without its patch sentence), the `upgraded` sentence and the `reask` sentence.
  - Step 1's *With `upgraded`* and *With a `restart`*.
  - Step 3's *After a yes that named Fable* (`fable`), the upgraded rerun's `written` sentence, the
    `restart --words` paragraph and block, and *On a rerun whose `start` gave `reask`*.
- `park.md`. Condition: `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints
  `parked`, or `verdicts` names `parked` or a `stop` whose `way` is `parked`. Holds: Step 0's
  `parked` sentence, Step 3's `park --clear`, the `gate` bullet's BUSY paragraph, the `parked`
  bullet's body and `park --wait`, and the stop's *A stop whose `way` is `parked`*.
- `answers.md`. Condition: a `decide` answer that needs clarifying, or that is or starts with
  `upgrade to Tier 2`, `move R<n> to Verification` or `add a requirement:`; an answer given once
  the reading holds a `decision`; or `verdicts` naming `move`, `amend`, `upgrade` or `spec`.
  Holds: the `decide` bullet's five paragraphs on typed, late, upgrading, moving and adding
  answers, and the bodies and commands of the `move`, `amend`, `upgrade` and `spec` bullets.
- `words.md`. Condition: the person gives words for a change at `stage: build` that answer no
  question asked, answers a finding, or says something about the queue (an instruction, its rank,
  name or check, or that it is done). Holds: *Words for a running change* with *A clarified text*,
  *Words about the queue*, and *Findings*' answer part (`tell --to <D>` and its clarified form).
  Core's paragraph on the queue living in the repo keeps its `instruct --list` sentence and points
  here.

**Land.**
- `SKILL.md` keeps Step 0 (its `under_way` sentence pointing to `resume.md`), Step 1 but for the
  cases' run, Step 2 whole, Step 3's accept-before-begin bullet, `--impact`, `--begin`, `--run`,
  *What the loop does* and *When the harness says the loop has exited*, then Step 4 and *Out of
  scope*.
- `cases.md`. Condition: a change in the batch has `cases` with a `scope` or an `unread`. Holds:
  Step 1's *Then each change's skills' cases, before the question*, and Step 3's cases bullet.
- `resume.md`. Condition: Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`,
  or a context summary has happened. Holds: *It stops at the first of these*, *Resuming* whole,
  and the *After a context summary* paragraph with `sweep`.

*What the loop does* stays: the supervisor reads it on every landing to follow the train, and
`tests/test_skills.py` asserts `filed_nits` under land's Step 3.

**The hook.** `cmd_instruct_hook()` builds `out` as it does today, but its first entry is
R13's line and `PROMPTS_DIR / "orienting.md"`'s text, read with `encoding="utf-8"`. A read that
raises `OSError` or `UnicodeDecodeError` gives R14's fallback instead. The read sits inside the
existing `try` region's discipline, so nothing escapes and the function still returns 0. The
open-instruction lines follow, as the intent orders them. Printing the file whole was chosen over
printing *The person's session* alone because a summary cuts both parts, and the order of picks
is in the first part.

**`orienting.md`.**
- *The order of picks* is rewritten per R11. Each group is a bold lead line over its numbered
  picks, numbered 1 to 10 straight through so "pick 6" means one thing. The four rules follow as
  a short list, then today's standing-instruction sentence, merged into the second rule.
- Pick 3 keeps its pointer to *Landing now or waiting*.
- *Recording instructions* goes. *How to check* is cut per R12. The example update goes. The
  opening note and *After a summary* change per R12.
- Nothing else in the file changes.

**`retro`'s `prose`.** `prose_metrics()` runs its per-skill loop a second time over
`sdlc.PLUGIN_DIR / FACTORY_DIR / "skills"`, the root `_skill_dirs()` already uses, when
`_factory_in_play(home)` is true. The second pass counts `scripts/factory.py` for `script_calls`
and applies no `OWN_REPO_BRANCHES` exclusion. A small inner function keeps one body for both
passes.

**The tests (R9).** Each test file that reads `SKILL.md` and asserts a moved sentence switches to
the skill's joined text, using a local copy of `_skill_text()` where it has none (test files don't
import each other), or to the named side file where the assertion is about that section (for
example, `words.md` for *Words for a running change*). An assertion that splits a section by
heading, such as `"### Words for a running change"` up to `"## Step 4"`, splits the side file
instead.

**Edge cases.**
- A run that meets two conditions reads both files. A rerun that is both a `restart` and `parked`
  reads `rerun.md` and `park.md`.
- A seed that is held reads `seed.md`, then `hold.md` at its answer.
- A side file read before a summary is read again (R3).
- An `orienting.md` that grows makes the hook print more. The file is the supervisor's prompt
  either way, read at the first build.

**Boundaries.**
- Always: text moves whole, each pointer states its condition, the WAITs stay where they are, and
  the hook exits 0.
- Asks first: nothing new. No new question, write or command is added.
- Never: a rule's meaning changes, a command is added or dropped, `allowed-tools` changes, or the
  hook writes, locks or prints in an agent's session.

## Contracts touched

- **One WAIT per writing skill, in `SKILL.md`, asked in a dialog with previews**
  (`test_every_wait_asks_in_a_dialog`, `test_every_wait_names_its_preview`). Both WAIT sections
  stay whole in `SKILL.md` (R4), so each heading, question, preview rule and `show the details`
  rule is where the tests read it.
- **Side files are part of the skill: named by `SKILL.md`, no frontmatter, WAIT, commit or
  `sdlc.py ship`.** Every new file is named (R1, R2). None holds a commit or `ship`: no build or
  land command commits, and the landing's commits run inside `factory.py`.
- **Narrow `allowed-tools`: a rule for every command, every rule used, plain commands only.**
  `allowed-tools` is unchanged (R5) and the commands are unchanged (R6). The rule tests already
  read side files.
- **Script calls are literally `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py`,
  and the skill runs `config` and names its `READS_CONFIG` keys.** Commands move byte for byte.
  `config` stays in each `SKILL.md`'s Step 0, as `test_skills_run_config` requires, reading
  `SKILL.md` alone.
- **The process doc's always-Tier-2 rule on a skill's WAIT step.** This change is Tier 2. What each
  WAIT approves, and when, is unchanged.
- **The factory's one hook** (`SessionStart`, `compact`, `instruct --hook`; it writes nothing,
  prints nothing in an agent's session and exits 0). The command and matcher are unchanged.
  Printing a file adds no write, lock or failure path (R13, R14).
- **`SESSION_PROMPTS`: `orienting.md` is never sent to an agent.** The hook prints it only in the
  supervisor's own session and prints nothing where `AGENT_SESSION_ENV` is set.
- **The scripts run on Windows.** The file is read with `encoding="utf-8"` and printed through
  `factory.py`'s UTF-8 streams. No platform module is added.
- **`retro` is read-only but for its report, and an item no record shows is `unmeasured`.**
  `factory_skills` is a new read-only figure, which the process doc counts as additive. It is
  present only where the factory's surface is already counted (`_factory_in_play()`).
- **Nothing about a project or a workspace.** The spec, side files and tests use no host name, and
  the session figures in the intent stay out of shipped text.
- **A doc's claim the change made false** (REVIEW.md). R16 lists every doc that describes the
  hook, the orienting prompt or `prose`.

No invariant needs to change.

## Alternatives rejected

- **Make `orienting.md` a skill, a script's output or part of `AGENTS.md`.** Claude Code already
  caches the prefix, so a skill or a script saves nothing. `AGENTS.md` would make every agent
  session pay for supervisor text.
- **Have the hook print only *The person's session*.** A summary cuts the whole file, and the
  order of picks, the part this change rewrites, is in the first half.
- **Keep the flat list of picks, or let focus items win outright within Start and Finish.** The
  person turned both down. A stopped run or a broken pipeline blocks the focus lanes too, so the
  groups keep their order and focus orders items only within a rank.
- **Pin the order of picks with a suite test.** Only a deliberate edit can break the order, which
  per the process doc's *Acceptance* makes it a `checks.md` section. The size ceiling is a suite
  test because accidental regrowth is exactly what it guards against.
- **Let the script name the side files to read, as `preflight`'s `branches` does for ship.** The
  conditions come up mid-loop (a `verdicts` step, the person's words) as well as at `start`. A
  `branches` list on `start` alone would cover only some of them and add a script contract. The
  fields the conditions use are already the script's.
- **Move parts of the WAIT sections (the hold's, Fable's and the seed's answer sets) to side
  files.** That would save about 1k tokens a build, but it would put what a yes approves outside
  the file where the WAIT is, which the intent's first constraint forbids.
- **Move land's *What the loop does* too, to reach about two thirds.** The supervisor reads it on
  every landing, and `tests/test_skills.py` asserts its `filed_nits` under Step 3. It is left for
  the person to decide (see questions).
- **Subtract instead of moving: cut rules the script already enforces** (Fable's refusals, the
  park's deadline). Each is a rule a run relies on, and the constraint is that no rule's meaning
  is lost. Moving is the only way to read less without dropping rules.
- **One side file per fragment, about fifteen of them.** Grouping by the condition that reads
  them keeps each pointer to one plain test and keeps a run that meets a condition to one read.
- **Two changes, the picks and the split apart.** The person asked for one. The picks rewrite
  waits on nothing and shares the docs review.
- **Keep a shorter example update in `orienting.md`.** The register entry asks for it to go, and
  *The update*'s prose already states every rule of the format.

## Verification

- `./check.sh`: ruff and format clean, pytest green with no skipped collection, and
  `claude plugin validate --strict` OK.
- `uv run --group dev pytest -q tests/test_skills.py tests/test_supervisor.py tests/test_retro.py tests/test_prompts.py`:
  green, including the new budget, hook and `factory_skills` tests.
- `wc -c plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md`: build's is
  under its ceiling (expected 30 to 45 KB, from about 90 KB), and land's under its own (expected
  about 29 to 31 KB, from about 39 KB).
- `sdlc.py accept` on the change runs each `checks.md` section named above, each exiting 0.
- `uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook` from the main
  checkout: the first line names `prompts/orienting.md`, the file's text follows whole, then the
  open instructions. `AGENT_SESSION_ENV=1` prints nothing.
- **The person's:** in a supervisor session with the factory read in place, run `/compact`. Check
  that the hook's output arrived whole: *After a summary*, the file's last section, should be
  visible, followed by the instruction lines. Claude Code may cap a hook's added context, and
  nothing in the repo can check that.
- **The person's:** run one `/sdlc-factory:build` on a seed and one on a change with a hold or a
  patch, and see the supervisor `Read` the side file the condition names and no other.
- **The person's:** the next `/sdlc:retro` shows `prose.factory_skills.build` and `.land` at the
  new sizes, with their `branches` (Moves O5).

