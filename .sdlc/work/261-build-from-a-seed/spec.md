---
id: 261
slug: build-from-a-seed
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 261 — Build from a seed in one answer: the intent, a Tier 2's spec and the run behind one yes · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Assumptions checked in the code, which these requirements rest on:

- `factory.py` never imports `sdlc.py`. It runs `sdlc.py`'s own `new`, `status --json` and `config` through `_sdlc()`, as autopilot's `open_seed()` does (`autopilot.py`).
- `find_change()` only finds a change whose branch and worktree already exist. So every command that works on a change by number refuses a seed, and the seed path needs commands of its own.
- `.sdlc/reports/` ignores itself (`_reports()` writes its `.gitignore`). A file under it never dirties a checkout or reaches a commit.
- `sdlc.py new` claims the number: from the GitHub issue it opens, or locally under the lock. Before `new`, no number exists and none may be shown as final.
- `AskUserQuestion` takes 2 to 4 options (`test_every_gate_offers_two_to_four_answers`).
- `status --json`'s `next_up` items carry each open seed's `id`, `kind` and `issues`, and leave out any seed an open change already takes (`autopilot.candidates()` relies on this).

R1. `factory.py seed <id>`, given a register id (`ENTRY_ID_RE`), prepares a private draft folder, `.sdlc/reports/seeds/<id>/`, and writes nothing else.
- It writes `entry.md` there: the entry's heading and lines, as `status --json` and the register give them.
- It prints JSON with these fields: `seed`, `folder`, `kind`, `title`, `closes` (the entry's `Issue:` numbers), `fixes` (the id, for a `[bug]`), `origin` (`host` only when the entry says `Origin: host`), `intent_template` (the host's override, else the plugin's), `outcomes` (each open outcome's id and `name`, from `sdlc.py config`), `ids_from`, `base` and `refusals`.
- Test: `tests/test_factory_seed.py::test_seed_prepares_a_private_folder_and_nothing_else` fails if the main checkout's `git status --porcelain`, its branch list, its worktree list or its `HEAD` changes, or if any file outside that folder is written.

R2. `seed` refuses, writing nothing and exiting 1, in each of these cases:
- the id is not among `status --json`'s `next_up` items (unknown, or already taken by an open change);
- the entry has an `Issue:` line that isn't `#N`;
- it runs from anywhere but the main checkout, or the main checkout is not on the base branch;
- `config` says `work.ignored`;
- `config` names a `commands.worktree_setup`;
- the argument holds `;` (a batch).

Each refusal names its way on. For the last two that is `/sdlc:intent <id>` and its `yes, for the factory`. Test: `test_seed_refuses_each_case_writing_nothing`, one case per refusal.

R3. With a seed id, `factory.py agent <id> --task spec` runs the spec-writer before any change exists.
- Before the agent runs, it writes `spec.md` into the seed folder: the spec template rendered as `sdlc.py`'s `render_template()` renders it, with `NNN` kept, the slug and title read from the draft `intent.md`, and today's date.
- It runs the agent as a session in the main checkout. The prompt is `common.head` naming the seed folder, then `spec.draft`, then a new `spec.seed` part. That part says the change isn't opened yet, and that its scaffold's frontmatter and its `# NNN` heading stay as they are.
- It files the reply with `_file_draft()` into the seed folder's `runs/`. The session id goes to `runs/spec-writer.sessions` and the figures to `runs/costs.jsonl`.
- It prints the same `to`, `questions`, `preamble` and `preview` fields as the change form.
- `--revise R<n>` (words read from the seed folder's `decisions.md`) and `--recheck` resume that session.
- It refuses, running no agent, when there is no seed folder, no draft `intent.md`, or a draft whose `tier:` isn't `2`.
- Tests:
  - `test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder` uses `_claude()` stand-ins, as `tests/test_factory_agent.py` does.
  - `test_seed_spec_scaffold_matches_render_template` compares the rendered scaffold with `sdlc.render_template(home, "spec.md", "NNN", slug, stamp, title)`.

R4. With a seed id, `factory.py start <id> --for build` writes nothing. Its JSON holds the same run fields as the change form: `reviewers`, `rounds`, `light`, `models_at` for the draft's tier, `max_runs`, `mode`, `ui` and `base`. It adds `seed`, `tier`, `slug` and `spec`, which is true for a Tier 2. `question` and `preview` are worded by a new `seed_question()` and the existing `build_preview()`:
- The question opens: `Open <seed> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <ids with names | no outcome>, <found in a host | found here>`.
- With `ids_from: github`, it adds `, opening its GitHub issue with this title and intent`.
- Then it adds `, in a new worktree and branch off <base>`.
- For a Tier 2, then `, write this spec (the spec-writer's draft run already spent)`.
- Then `build_question()`'s run clauses, unchanged.
- The answers are `(yes / edit the intent / revise a requirement / change the tier)` for a Tier 2, and `(yes / edit the intent / change the tier / no)` for a Tier 1.
- Without a product doc, the serving clause is left out.
- `preview` is the draft intent's frontmatter lines and its `## Problem` and `## Outcome`, then, for a Tier 2, the spec draft's `## Requirements`, then `build_preview()`'s lines, cut by `_preview_cut()`.
- Tests:
  - `test_seed_question_names_tier_serving_origin_issue_and_spend` covers each clause in each case.
  - `test_seed_question_offers_two_to_four_answers`.

R5. `start` records what it showed. In the seed form it writes no file but `shown` in the seed folder: the SHA-256 of the draft `intent.md` and, for a Tier 2, of `runs/spec-draft.md`. This is the one write `start` makes, and only in the seed form. Test: `test_seed_start_writes_only_shown`.

R6. Nothing public or committed happens before the yes. A scratch-repo test runs `seed`, the spec agent (with a stand-in) and `start` in the seed form, with `archive.target = "github"` and the fake `gh` of `tests/test_archive.py`. Test: `test_nothing_public_before_the_yes` fails if any of these happens:
- the fake `gh` is called;
- a branch, worktree or commit is made;
- `.sdlc/last-id` is written;
- `.sdlc/work/inbox.md` changes.

R7. `factory.py open-seed <id>`, run only after the yes, opens the change.
- It refuses, running no `new`, when the draft `intent.md` or `runs/spec-draft.md` no longer hashes to what `shown` holds.
- It runs `sdlc.py new <slug> --tier <t> --title "<title>" --worktree` through `_sdlc()`, from the main checkout.
- It then writes the change's `intent.md`. The frontmatter is `new`'s scaffold, kept line for line (`id:` as written, never through YAML). These lines are set in place: `idea:`, `serves:`, `origin:`, `depends_on:`, `closes:` (when the entry has issues) and `fixes:` (for a `[bug]`). There is no `opened_by:` line.
- Below the frontmatter is the draft's body, byte for byte, except that its first `# NNN` heading gets the number.
- Tests:
  - `test_open_seed_writes_the_approved_intent` fails if any body byte differs, if `id: 012` is rewritten, or if `opened_by:` appears.
  - `test_open_seed_refuses_a_draft_changed_since_shown`.

R8. For a Tier 2, `open-seed` moves the seed folder's `runs/spec-draft.md` into the change's `runs/`.
- Its frontmatter is replaced by the change's scaffold `spec.md` frontmatter, line for line, and its first `# NNN` heading gets the number. Nothing else changes.
- The unchanged `write-spec <NNN>` then copies it into `spec.md`.
- Test: `test_seeded_spec_differs_from_the_shown_draft_only_in_frontmatter_and_number` runs `open-seed`, then `write-spec`, and compares the result with the draft `start` hashed.

R9. `open-seed` moves the seed folder's `runs/spec-writer.sessions`, `runs/costs.jsonl`, `runs/spec-questions.md` and `decisions.md` into the change folder. So `stage <NNN> test`'s `cost` counts the spec-writer's run, and `--revise` ids continue from the ones already there. Test: `test_seed_spend_is_counted_in_the_change`.

R10. `open-seed` then finishes the opening:
- It records the change's `closes:` in the ledger (`record_closes()`), as `start` does today.
- It runs `sdlc.py sync <NNN>`. A failed sync is reported in `sync` and is not a refusal.
- It prints `change`, `worktree`, `head` (the new worktree's `HEAD`, the `--head` every `verdicts` gets) and `issue`, when `new` opened one.
- It removes the seed folder last.
- Test: `test_open_seed_reports_head_and_removes_the_seed_folder_last`.

R11. A rerun of `open-seed` after a stop finishes the opening and never runs `new` twice. Right after `new` succeeds, `open-seed` writes `opened` (the change's `NNN-slug`) in the seed folder. A rerun that finds it skips `new` and finishes the steps still owed. Test: `test_open_seed_rerun_never_runs_new_twice`, with a stand-in that stops after `new`.

R12. `factory.py seed <id> --discard` removes the seed folder and nothing else. It refuses once `opened` exists. The register is never edited on any path. Test: `test_discard_removes_only_the_seed_folder` fails if `.sdlc/work/inbox.md` or anything outside the folder changes.

R13. Building an existing change by number works exactly as today. Every existing test in `tests/test_factory_*.py` passes unchanged. `test_start_by_number_has_no_seed_clause` asserts that `start <NNN> --for build` prints no `seed` key and that its question opens as `build_question()` words it now.

R14. `plugins/factory/skills/build/SKILL.md` gains the seed path:
- Its `argument-hint` names a register id.
- Its description says it also opens a seed.
- It adds `Bash(...)` rules for `factory.py seed *` and `factory.py open-seed *`.
- It keeps exactly one `WAIT` heading, which the seed path shares.
- It names the draft `intent.md` and the seed folder's `decisions.md` as the only files it writes before the WAIT.
- It tells the supervisor to show `serves:` and `origin:` as `/sdlc:intent`'s Step 3 does: with where each came from.

Test: `tests/test_skills.py` passes as it stands (every command has a rule, every rule is used, one WAIT, 2 to 4 answers, a preview). A new test, `test_build_skill_opens_a_seed_behind_its_one_wait`, fails if the skill doesn't run `open-seed` after its WAIT heading or runs `seed` after it.

R15. `/sdlc:intent`'s `yes, for the factory` keeps working. `skills/intent/SKILL.md` is untouched, and the existing test of its factory form (093 R5) still passes.

R16. The docs say what the code now does:
- AGENTS.md's *Writes before a WAIT* names the seed draft folder (see Contracts touched).
- The factory README's command list and file list name `seed`, `open-seed` and `.sdlc/reports/seeds/<id>/`.
- `docs/PROCESS.md`'s `/sdlc-factory:build` node lists the commands it calls.

Test: `test_seed_commands_are_documented` reads AGENTS.md and the factory README for `open-seed` and `.sdlc/reports/seeds/`. `tests/test_feature_map.py` passes.

## Design

**Shape.** One question, four new script surfaces and no new agent. The supervisor drafts the intent itself, in its own turn, as `/sdlc:intent` does, so the spec-writer is the only agent run before the yes. A Tier 1 seed spends nothing before it.

**The skill's seed path** (`/sdlc-factory:build 2026-12-04-34`). The argument's shape decides the path. A register id goes to the seed path; anything else is the change path, as today. The seed path runs these steps:

1. `factory.py config && factory.py seed <id>`. If there are refusals, show them and stop.
2. Draft the intent from `entry.md` and the code, in the intent template's shape (`intent_template`):
   - frontmatter with `id: NNN`, `slug:`, `tier:`, `depends_on:`, `serves:`, `origin:` (from `seed`'s `origin`), `idea: <id>`, and `closes:`/`fixes:` from `seed`'s fields;
   - Problem and Outcome;
   - an Approach for a Tier 1.

   Propose the tier from the process doc as `/sdlc:intent`'s Step 2 does. Propose `serves:` as its Step 1 does. Take in no nit unasked. `Write` the draft to `<folder>/intent.md`.
3. For a Tier 2, run `factory.py agent <id> --task spec` in the background and end the turn (`<seed>: spec-writer started`). On exit, check the draft as Step 1 does today, with `--recheck` once.
4. `factory.py start <id> --for build`. Show the draft intent with the provenance comments on `serves:` and `origin:`, the spec draft and its questions, and then the run, as Step 1 shows it today.
5. The WAIT: ask `start`'s `question` literally, with `start`'s `preview` on each yes option.
6. On `yes`: run `factory.py open-seed <id>`. For a Tier 2, then run `write-spec <NNN> && stage <NNN> design && stage <NNN> build`; for a Tier 1, run `stage <NNN> build`. Strike the open questions the spec resolved, as today. Then continue at Step 3's loop with `open-seed`'s `head`.

The other answers:
- **`edit the intent`:** take the person's words, rewrite the draft and ask again. For a Tier 2, also send the spec-writer `--revise R<n>` with `the intent was edited: <words>`, so the spec follows the intent. That costs one more run, and the question says so again.
- **`revise a requirement`:** works as today, with the words in the seed folder's `decisions.md`.
- **`change the tier`:** edit `tier:`, adding or removing the Approach. Going to Tier 2 runs the spec-writer. Going to Tier 1 leaves the spec draft unused.
- **No:** a dismissed dialog, a typed no, or `no` on a Tier 1. Run `seed <id> --discard`. The seed stays in the register.

`fresh` doesn't run on the seed path: the spec is drafted in the main checkout on the base branch, and `new` branches the worktree from that same base.

**The seed folder** is `.sdlc/reports/seeds/<id>/`, under the self-ignoring reports folder. It holds these files, and a crash leaves nothing behind in git:

| File | Written by | When |
|---|---|---|
| `entry.md` | `seed` | first |
| `intent.md` | the supervisor | as it drafts |
| `spec.md` (scaffold) | `agent` | before the spec-writer runs |
| `runs/spec-draft.md`, `runs/spec-questions.md`, `runs/spec-writer.sessions`, `runs/costs.jsonl` | `agent` | with each run |
| `decisions.md` | the supervisor | only for revise words |
| `shown` | `start` | when it asks |
| `opened` | `open-seed` | after `new` succeeds |

**`open-seed`'s order**, so a rerun resumes. It checks `shown`, then runs `new` and writes `opened`. Then it writes `intent.md`, moves `runs/` and `decisions.md` (rewriting the spec draft's frontmatter and number), runs `record_closes()` and `sync`, and removes the folder. Each step after `opened` can be repeated safely: it writes the same bytes, or finds its file already moved.

The intent-writing function, `seeded_intent()`, is `factory.py`'s own. It sets frontmatter lines in place, the way autopilot's `opened_intent()` does, without its `opened_by: autopilot`. Both get the number by the same `# NNN` heading rule, which a test pins against `autopilot.NNN_HEADING_RE`.

**Reused unchanged:**
- `build_question()`'s run clauses and `build_preview()`;
- `_file_draft()`, `_spec_preview()` and `_preview_cut()`;
- `_claude()`, `record_cost()`, `model_for("spec-writer", cfg, 2, "full")` and `load_config()`;
- `write-spec`, `stage` and the whole loop from `verdicts` on;
- `sdlc.py`'s `new`, `sync`, `status --json` and `config` through `_sdlc()`.

**Edge cases:**
- The number shown is always `NNN`, never one `next` guessed, since the issue or the lock decides it at `new`.
- Another session takes the seed between `start` and the yes: `new` succeeds, but `status --json` would now show two changes taking it. So `open-seed` checks `next_up` again before `new`, refuses, and runs nothing.
- `new` refuses (GitHub unreachable, slug taken): `open-seed` reports it and the seed folder stays. Fix the slug with `edit the intent`, or retry.
- The person answers `yes, <words>`: their words go to the builder as today, once the change exists (written to the change's `decisions.md` after `open-seed`).

## Contracts touched

- **Writes before a WAIT (AGENTS.md, *Writes before a WAIT*).** The seed path writes the draft folder before its WAIT: `seed`'s `entry.md`, the supervisor's draft `intent.md`, the spec-writer's run records and `start`'s `shown`. Each one stays under `.sdlc/reports/`, which ignores itself. None of them commits, opens an issue, makes a branch or decides anything. This is the same class as `runs/spec-draft.md`, which the build skill already writes before its WAIT. **Editing the policy doc:** the design adds the seed folder to that paragraph as a seventh named exception, so "Six" becomes "Seven". That edit is the person's decision; approving this spec makes it.
- **Core never runs `factory.py`; `factory.py` never imports `sdlc.py`.** Both still hold. The factory opens the change through `sdlc.py new` via `_sdlc()`, as autopilot does, and core is untouched.
- **The factory runs a host's command only in `gate` and `check` (`_run_check()`).** `commands.worktree_setup` is a host command, so the seed path refuses a repo that sets one (R2) instead of running it, and points to `/sdlc:intent`.
- **Every writing skill has exactly one WAIT, asked in a dialog with 2–4 answers and a preview.** The seed path shares build's one WAIT heading. Tier 2's four answers leave `no` to a dismissed dialog or a typed no, which the test already reads as a no. Tier 1 keeps `no`.
- **A WAIT approves what is written.** `shown`'s hashes make `open-seed` refuse a draft that changed after it was shown. The body is written byte for byte. The only bytes the person didn't see are the frontmatter `new` stamps and the number in the `# NNN` heading, which no one can know before the yes. The question says `NNN (if still free when created)`, as `/sdlc:intent`'s does.
- **Frontmatter read and set as text, never YAML.** `seeded_intent()` sets lines in place. `id:` is never rewritten.
- **The register is committed only by `inbox-commit`, on the base branch.** Nothing on this path edits it. `idea:` alone marks the seed taken, as `/sdlc:intent`'s Step 5 says.
- **Numbering has one scheme and never falls back.** Only `new` claims a number. Nothing here reads or writes `.sdlc/last-id`.
- **`serves:` and `origin:` are the person's call.** No `opened_by:` is written, so the retrospective counts them as the person's. They are shown with their provenance, and the question names both.
- **Paths to `.sdlc/work/` are built from `work_rel()`.** `factory.py`'s copy is used for every change path here.
- **Narrow `allowed-tools`.** Each new command gets its own exact rule, and the bash blocks hold no `if`. The argument's shape is the skill's one branch, in prose.
- **The scripts run on Windows.** Every new write passes `newline="\n"` and UTF-8, every new subprocess goes through `_sdlc()`, and the seed path is compared with `as_posix()`.
- **Nothing public names the agent.** The issue `new` opens and `sync` fills holds the intent's text alone.
- **Always Tier 2 (`.sdlc/SDLC.md`).** This changes what a skill's WAIT approves, so it is Tier 2.

## Alternatives rejected

- **Make the worktree before the yes and remove it on a no.** In GitHub numbering, `new` opens a public issue to claim the number, so the issue would exist before the yes. The intent forbids that.
- **Have autopilot's intent-writer draft the intent (`agent --task intent`).** That is an extra paid run, and the intent says the spec-writer is the only spend. It is also refused outside autopilot's run, by design.
- **Call autopilot's `open_seed()`.** It stamps `opened_by: autopilot`, which would count the person's yes as autopilot's call. It runs the intent-writer. Changing it would mean editing `autopilot.py`, a `[review] sensitive` path, for a mode it isn't part of.
- **Keep the drafts in the git common dir, as train and autopilot state are.** The spec-writer is a `claude -p` session that reads files from its checkout. The common dir holds state, not artifacts the person reads. `.sdlc/reports/` is where autopilot already keeps its intent drafts, and it ignores itself.
- **Let `/sdlc:intent` start the factory.** Core never runs `factory.py`, and a skill can't start another skill.
- **Run `commands.worktree_setup` from `open-seed`.** That breaks the rule that `_run_check()` is the factory's only way to run a host command.
- **A seed form for `/sdlc-factory:spec`, and batches of seeds.** Neither is in the intent's Outcome. A batch would put several spec drafts behind one 40-line preview.
- **Show `sdlc.py next`'s number in the question.** It is a guess that another issue can take, and writing it into the draft would make the written bytes differ from the shown ones whenever the guess was wrong.

## Verification

Run by the factory, with no person present:

- `./check.sh` ends green: ruff, the formatter, pytest across the cores, and `claude plugin validate --strict`.
- `uv run --group dev pytest tests/test_factory_seed.py -q` passes every test named in R1–R16.
- `uv run --group dev pytest tests/test_skills.py tests/test_feature_map.py tests/test_factory_agent.py -q` passes, with nothing skipped that passed before.

The person's:

- In a session started with `claude --plugin-dir .claude/worktrees/261-build-from-a-seed` in a scratch host with the factory enabled, run `/sdlc-factory:build <a seed id>` for a Tier 1 seed and then for a Tier 2 seed. Healthy looks like this:
  - Before the dialog, there is no new branch, worktree or issue, and `git status` is clean.
  - The dialog shows the intent, with `serves:` and `origin:`, then the spec's Requirements (Tier 2), then the run.
  - The yes opens the change, writes `intent.md` and `spec.md` as shown, with only the number filled, and the spec-writer appears.
  - A dismissed dialog leaves the seed in `/sdlc:status` and `.sdlc/reports/seeds/` empty.

  This is a paid run.
- `sdlc.py run-cases` for any skill case this adds, which is paid.
