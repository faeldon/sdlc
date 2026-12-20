---
id: 486
slug: spec-writer-reads-the-design-notes
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 486 — The spec-writer reads the supervisor's design notes from the discussion, kept out of the repo · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Facts checked in the code, which the design rests on:

- A seed's spec-writer runs in the main checkout (`cmd_seed_spec()`, `_claude(argv, main)`). Its drafts sit in `.sdlc/reports/seeds/<lead>/`, under a `.sdlc/reports/` that ignores itself (`_reports()` writes `*` to its `.gitignore`).
- A change's spec-writer, and every other agent of a change, runs in the change's own worktree (`change_root()`, `find_change()`, `_claude(argv, root)`). That covers a restart, an upgrade, a released hold and `/sdlc-factory:spec` alike. No factory agent today reads a file outside its session's checkout. The one precedent for a file an agent reads under an ignored `.sdlc/reports/` is `shots()`, which writes to the worktree's own `.sdlc/reports/shots/`.
- A change's `runs/` is committed with the change (factory README, *All of it is committed with the change*), so nothing private may go there.
- `open-seed` moves `SEED_MOVES` into the change's folder and then removes the seed folder whole (`shutil.rmtree(folder)`). A file left in the seed folder is lost at the yes.
- Close removes a change's worktree with a plain `git worktree remove` (`_step_remove_worktree()`). git refuses that call for untracked files, not for ignored ones.
- `sdlc.py resolve` stages the worktree whole (`add -A`) when it is dirty. `fresh` runs it, so a notes file in a worktree must be ignored from its first write, or a resolve can sweep it into a commit.
- `tests/test_nothing_local.py` lists files with `ls-files --cached --others --exclude-standard`, so it never reads an ignored file.

R1. **A seed's notes path.** A seed's design notes are `notes.md` in its seed folder (`.sdlc/reports/seeds/<lead>/notes.md`), named by one constant in `factory.py`. `seed --discard` removes them with the folder and nothing else. A test in `tests/test_factory_seed.py` fails if a discarded seed's notes survive.

R2. **The notes part of the spec prompt.** `plugins/factory/prompts/spec.md` gains one part, `## notes`, filled with `${path}`, and `PROMPT_PARTS["spec"]` declares it as `"notes": "path"`. Its one line tells the spec-writer six things:
- design notes from the person's discussion with the supervisor are at `${path}`, the supervisor's reading of that talk, which the person was shown;
- read them, as they stand now, after the intent;
- each decision in them becomes a requirement, goes under *Alternatives rejected*, or is named in its questions as not taken, with why;
- where the notes and the intent disagree, the intent wins, and the disagreement is named in its questions;
- never copy into the spec a path outside the repo, another repo's name or a pasted document, since the spec is committed and public and the notes never are;
- an image or file they name that it can't read is named in its questions as unread.

`prompt_refusal("spec")` passes on the shipped file, and the existing prompt-file tests (`tests/test_prompts.py`) fail on a mismatch between the part and `PROMPT_PARTS`.

R3. **A seed's spec run reads the notes.** When a seed's `notes.md` exists, `seed_spec_prompt()` sends the `notes` part, its path relative to the main checkout, both with a first draft and with a `--revise` run. It never sends it with a `--recheck`. With no notes file, the prompt is byte for byte what it is today. A test in `tests/test_factory_seed.py` fails if:
- the part is missing from a first draft or a revision when the notes exist;
- the part is present on a recheck;
- the prompt differs from today's when no notes exist.

R4. **A change's spec run reads the notes.** A change's notes are `.sdlc/reports/notes.md` in the checkout its agents run in, the change's worktree: the change's notes path. When that file exists, `_task_prompt()` sends the `notes` part, with that path relative to the checkout, on `--task spec`: a first draft, an upgraded draft and a `--revise` run, never a `--recheck`. With no file, the prompt is unchanged. A test in `tests/test_factory_seed.py` (or the change-prompt tests beside it) fails on each of those cases.

R5. **`agent` names the notes it sent.** `agent --task spec`, for a seed or a change, gives a `notes` field in its JSON: the path it named, or null when it sent none. A test fails if the field is missing, or non-null when no notes exist.

R6. **An unignored notes file never reaches a session.** Before any session, `agent --task spec` makes sure `.sdlc/reports/` ignores itself, in the session's checkout (`_reports()`). It then refuses, running no session and writing no run record, when the notes file exists but `git check-ignore -q` says git doesn't ignore it: tracked on the branch, or not ignored. The refusal names the path and says to remove it from git. A test fails if a session starts, or a run record appears, with a tracked notes file.

R7. **`start` gives a change the notes path.** `start <NNN> --for spec` and `start <NNN> --for build` make sure the change's checkout has `.sdlc/reports/` with its self-ignoring `.gitignore` before they return with no refusals. They give `notes` as three fields:
- `path`: absolute, the target of the skill's `Write`;
- `exists`;
- `lines`: its line count, or null.

A notes file written to that path is never shown by `git status --porcelain` in the worktree. A test fails if:
- the field is missing;
- `.sdlc/reports/.gitignore` isn't there after `start`;
- `git status --porcelain` lists a notes file written after `start`.

`start` writes nothing else new, and nothing at all for another purpose.

R8. **The seed's question shows the notes.** `start <lead> --for build` gives `notes`, with fields of the same names: `path` relative to the main checkout, `exists` and `lines`. It always gives the field. When the notes exist, `seed_preview()` adds one line after the run's setup line:

`Design notes: <path> (<n> lines), read by the spec-writer and kept, ignored, in the change's worktree`

With no notes, the preview is byte for byte today's. The question's text is unchanged either way. A test fails on the line's absence with notes, or its presence without.

R9. **`shown` covers the notes.** `cmd_seed_start()`'s `shown` records `notes`: the file's sha256, or null when there is none. `_shown_refusals()` refuses `open-seed`, running no `new`, when the notes' presence or hash differs from what was shown. The refusal says the design notes changed since `start` showed them, and to run start again. A `shown` written before this change has no `notes` key: it is read as null, so a seed with no notes still opens. A test fails for each of these cases:
- notes added after `start`;
- notes edited after `start`;
- notes removed after `start`;
- an old `shown` with no notes file still opening.

R10. **`open-seed` moves the notes to the worktree, never to the change's folder.** After `new` and before the seed folder is removed, `open-seed` makes sure the worktree's `.sdlc/reports/` ignores itself (`_reports(tree)`), then moves the seed's `notes.md` to the change's notes path. It never puts them in the change's folder. A rerun after a stop part way finishes the move, or finds it done, and never fails on it. A test fails if, after `open-seed`:
- the notes aren't at `<worktree>/.sdlc/reports/notes.md`;
- `git status --porcelain` in the worktree lists them;
- any file under the change's folder holds the notes' text;
- a rerun from a stop between the move and the folder's removal refuses.

R11. **Close and drop remove the notes with the worktree.** A worktree holding `.sdlc/reports/notes.md` under its self-ignoring `.gitignore` is removed by a plain `git worktree remove`, the call `_step_remove_worktree()` makes, with no `--force`. A test fails if git refuses it. No core code changes for this.

R12. **Nothing else names the notes.** The notes path is named in four places alone:
- the spec prompt's `notes` part;
- `factory.py`'s seed and spec code: `seed_spec_prompt()`, `_task_prompt()`'s spec branch, `cmd_seed_start()`, `cmd_start()`, `_shown_refusals()`, `cmd_open_seed()` and `agent`'s spec refusal;
- the build and spec skills;
- the docs.

No other prompt file, no file under `scripts/` (core, `board.py`, `factory_records.py` and the trackers included), and neither `landing.py` nor `autopilot.py` names it. A test greps those files and fails on a mention.

R13. **The build skill's seed steps.** `plugins/factory/skills/build/SKILL.md` says each of the following:
- **S2:** when the seed was designed in discussion beyond what its register entry says, the supervisor `Write`s `<folder>/notes.md` before S3 and S4, in prose. The notes hold the decisions and why, the options turned down and why, examples (a rendered output, a sample) and the person's words where they matter. A seed with nothing discussed has none.
- **S4:** with `start`'s `notes.exists`, the notes are shown whole, beside the draft intent, named as the supervisor's reading of the talk and not the person's words.
- **The seed's answers:** `edit the intent` may correct the notes too. When the notes changed, the revision's words say so (`the intent was edited: …; the design notes were corrected: …`).
- The sentence naming the only files the session writes before the yes adds `notes.md`.

Checked by a `checks.md` section that greps the skill for each of these.

R14. **The build and spec skills for an open change.** `plugins/factory/skills/build/SKILL.md` Step 1 and `plugins/factory/skills/spec/SKILL.md` Step 1 each say four things:
- when the change was designed in discussion beyond its intent, the supervisor writes the notes to `start`'s `notes.path`, after `fresh` and before the spec-writer starts;
- the supervisor shows them in the same turn, and they are kept, ignored, in the change's worktree for its later spec runs;
- the notes are a named write before the WAIT that decides nothing, as the `decisions.md` revise line is;
- when `agent`'s `notes` is set, the notes' path and line count are shown beside the draft at the WAIT.

Checked by a `checks.md` section grepping both skills. No `allowed-tools` rule is added, since both skills already list `Write`, and `tests/test_skills.py` stays green.

R15. **The spec-writer's own instructions.** `plugins/factory/agents/spec-writer.md`'s *What you're given* names the design notes the prompt may point to, read after the intent, and its *How to write it* says how each decision in them is accounted for: the R2 rule in the agent's words. Its `tools:` stay `Read, Grep, Glob`. Checked by a `checks.md` section. The agent's tools are pinned by the existing agent tests.

R16. **The docs say it.**
- The factory README's seed-folder listing names `notes.md`, which `open-seed` moves to the worktree's `.sdlc/reports/notes.md`, never committed.
- `cmd_seed_start()`, `cmd_start()`, `_shown_refusals()` and `cmd_open_seed()` have docstrings that name the notes.
- In `AGENTS.md`, the *Writes before a WAIT* sentence on the seed path names the notes among what it drafts.
- `docs/FEATURES.md` gets a line only if `tests/test_feature_map.py` asks for one, since no command or key is added.

Checked by a `checks.md` section, and `tests/test_feature_map.py` stays green.

R17. **A seed or change with no notes runs exactly as today.** This is covered by the no-notes cases of R3, R4 and R8 together with the old-`shown` case of R9, and by the full gate, `./check.sh`, passing.

## Design

**Where the notes live.** Each copy lives in one place, inside the checkout the reading session runs in and under a `.sdlc/reports/` that ignores itself:

| Phase | Path | Checkout | Spec-writer's working directory |
|---|---|---|---|
| Seed, before the yes | `.sdlc/reports/seeds/<lead>/notes.md` | main checkout | main checkout |
| Change, after `open-seed` or written for a `/sdlc:intent` change | `.sdlc/reports/notes.md` | change's worktree | change's worktree |

The worktree is keyed by the change already, lives from `new` to close, and every later spec run of the change runs in it: a restart, an upgrade, a released hold, `/sdlc-factory:spec`. Close and drop remove it with the notes in it, as they already remove a UI review's screenshots there (R11). So no core code learns about the file, and nothing in the main checkout accumulates.

**Constants and helpers in `factory.py`.**
- `SEED_NOTES = "notes.md"`.
- `CHANGE_NOTES = REPORTS / "notes.md"`.
- A helper `_notes(path) -> dict` returns `{"path", "exists", "lines"}`. It reads only the file's line count and never parses it: the script never reads what the notes say. Only `shown` hashes them.

**The prompt.** One new `notes` part in `prompts/spec.md` (R2), sent beside the parts already sent (R3, R4):
- In `seed_spec_prompt()`, after `spec.seed` and the nits offer on a first draft, and after the `revise` part on a revision.
- In `_task_prompt()`'s spec branch, after `draft` (and `upgraded`, and the nits offer), and after `revise`.

A recheck is about the draft's form, not its content, so it gets no notes part. The prompt names a path only: the notes' text never goes on `claude`'s command line, whose length a pasted document would break, on Windows first.

**Showing them (seed).** `cmd_seed_start()` gives `notes`, adds the notes' sha256 to `shown`, and `seed_preview()` adds its one line (R8). The skill shows the notes whole above the dialog, as it shows the draft intent whole; the dialog's preview only names them, so the requirements stay inside the 40 lines. `_shown_refusals()` checks them like the draft intent (R9).

**Showing them (open change).** `start --for spec|build` makes sure `.sdlc/reports/` ignores itself in the change's checkout and gives `notes` (R7). The skill writes the notes there only after `start` and `fresh`, so neither a resolve's `add -A` nor `git status` ever sees them. `agent --task spec` repeats the `_reports()` call and refuses a notes file git doesn't ignore (R6). That one `check-ignore` call covers a tracked file and a missing ignore alike. Its `notes` field (R5) tells the skill to show them at the WAIT.

**Moving them.** `cmd_open_seed()`, after `SEED_MOVES` and before `shutil.rmtree(folder)`, calls `_reports(tree)` and then `shutil.move(folder / SEED_NOTES, tree / CHANGE_NOTES)` when the seed file exists (R10). A rerun after a stop finds either the seed file (and moves it) or the target already in place.

**Who writes and who reads.**
- The supervisor writes the notes, with `Write`, from the discussion, only when there was one (R13, R14).
- The person may correct them through `edit the intent`.
- The spec-writer reads them.
- `start` hashes and counts their lines, `open-seed` moves them, and nothing else reads or names them (R12).
- Autopilot never writes notes: it has no discussion, and no autopilot skill names the path. A change it restarts reads notes the person was shown when they were written.

**Edge cases.**
- **A Tier 1 seed with notes:** hashed, shown and moved the same way, since an upgrade to Tier 2 later reads them. Its builder never does.
- **A hold-only Tier 2:** no spec yet. The notes move at `open-seed`, and the spec run on the hold's release reads them in the worktree.
- **`change the tier`:** leaves the notes as they are.
- **A seed whose notes are removed after `start`:** refused (R9), as a removed draft would be.

## Contracts touched

- **Writes before a WAIT** (AGENTS.md, *Writes before a WAIT*). The seed path's exception already covers the drafts in `.sdlc/reports/seeds/<lead>/`, and its notes are one more such draft: deciding nothing, ignored, shown at the seed's question, and refused by `open-seed` if changed after it. For an open change, the notes are a skill-level named write before the spec or build WAIT, the same kind as the `decisions.md` revise line already named there: in an ignored file, in the change's own worktree, deciding nothing, and shown before and at the WAIT. `start` making sure `.sdlc/reports/` exists writes only a self-ignoring `.gitignore`, as `shots` and the eval already do. **This widens the seed path's named exception by one file, and AGENTS.md's sentence on it is edited to say so (R16).** It is the person's call, made by approving this spec. No new item joins the eight.
- **Nothing about a project** (`tests/test_nothing_local.py`). The notes may hold local paths, other repos and pasted documents, so they are never committed: they live only under an ignored `.sdlc/reports/` (R6, R7, R10), never in a change's folder, whose `runs/` are committed. The prompt forbids copying such things into the spec (R2), which is committed. The scan lists only files git doesn't ignore, so it never reads them.
- **Agents that judge have no Write.** The spec-writer keeps `Read, Grep, Glob` (R15). Only the supervisor, a person-facing session with `Write` already granted, writes the notes.
- **Narrow `allowed-tools` and one WAIT per writing skill** (`tests/test_skills.py`). No new bash command, no new rule, no new WAIT. The seed question's wording is unchanged, and only its preview gains a line (R8). The skill still asks the script's question literally.
- **The person's words never go on a command line.** The notes are written with `Write`, and the prompt names their path, never their text.
- **The factory and core apart.** `factory.py` never imports `sdlc.py`. Core reads nothing new and names nothing new (R12). Close's worktree removal is unchanged (R11).
- **`.sdlc/work/` is committed.** The notes never enter it (R10).
- **The scripts run on Windows.** Moves use `shutil.move`, any text the script writes passes `newline="\n"`, and paths shown are `as_posix()`.
- **Review classes** (`.sdlc/REVIEW.md`):
  - *A commit that stages what the change didn't write:* answered by ignoring the notes before their first write.
  - *A state an off-path end leaves:* `--discard`, drop and close each remove the notes with their folder or worktree.
  - *A doc's claim the change made false:* R16 lists each doc and docstring.
  - *A reader of what an agent writes:* the script never parses the notes, only hashes them and counts their lines.

## Alternatives rejected

- **The main checkout's `.sdlc/reports/notes/<NNN-slug>.md`,** which the intent leans to. A change's spec-writer runs in the worktree, and no factory agent reads outside its own checkout today. A headless session's `Read` of a path outside its working directory can't be relied on to pass the permission mode. Making it work takes either a copy into the worktree before each run (two copies, one stale) or a new `--add-dir` scope on the session (a wider read for the spec-writer). And close would have to remove the file, which is core learning a factory file, or leave it to pile up. The worktree is keyed by the change already, lives exactly as long as every spec run that needs the notes, and is removed by close with them in it.
- **The git common dir.** It is outside every checkout, so it has the same read problem, and the person can't find or edit the notes there to correct them.
- **The change's folder or its `runs/`.** Both are committed with the change and public, which is the leak the intent rules out.
- **The notes' text in the prompt.** The prompt is `claude -p`'s argument. A pasted document overruns Windows' command-line limit, and the notes would be in every process listing.
- **The subtraction: a longer intent, or a *Discussion* section in the intent template.** The intent is committed and public and should stay the short record of what the change is for. A template edit is under `[review] irreversible` and reaches every host's intents. Revision lines in `decisions.md` hold only the person's words, never the supervisor's reading.
- **A `notes` command.** The intent asks for none. `start` gives the path, `Write` writes it, and `open-seed` moves it.
- **Showing the notes in the dialog's preview.** They can be long and would push the spec's requirements past the 40-line cut. The preview names them, and the skill shows them whole above it.

## Verification

Run on the change, unattended:

```sh
uv run --group dev pytest tests/test_factory_seed.py tests/test_prompts.py -q
./check.sh
```

Healthy output:
- The first command passes, with the new notes tests collected (not zero).
- `./check.sh` ends green: ruff, the formatter check, pytest across the suite and `claude plugin validate --strict`.
- `factory.py accept <NNN>` runs `checks.md`'s sections for R13–R16, each exiting 0.

The person's, since it is a paid run (the process doc's *Checks only a person runs*):
1. Design a seed in discussion, run `/sdlc-factory:build <id>`, and confirm the supervisor writes `.sdlc/reports/seeds/<id>/notes.md` and shows it whole beside the draft intent.
2. Confirm the dialog's preview carries the `Design notes:` line, and that the spec draft's questions account for each decision in the notes.
3. Edit the notes after the question, say yes, and see `open-seed` refuse. Run `start` again and say yes, and see the notes land in the worktree's `.sdlc/reports/notes.md` with `git status` clean.
4. Close the change, and see the worktree, notes included, removed without a refusal.

