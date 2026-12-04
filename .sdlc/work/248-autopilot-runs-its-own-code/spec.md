---
id: 248
slug: autopilot-runs-its-own-code
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 248 — Autopilot runs the code it began with · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

The intent offers two routes: pin a copy of the plugin's code, or hold any change to it. This
spec takes the second, **hold**: "a run under way always holds a change to the running plugin's own
scripts, agents and prompts, whatever `guards` says, saying why". It adds a check that the code a
run started with is still the code on disk. *Alternatives rejected* gives the code that makes
pinning too costly. Every check below is in `tests/test_autopilot.py` unless named otherwise, and
none needs a person.

Nits taken in: none.

R1. `own_paths(main)` in `autopilot.py` lists the running plugin's own code as paths relative to
the repo, for the plugin read in place from inside the main checkout. From the `sdlc` root it lists
`scripts/`, `templates/`, `guide/`, `hooks/` and `.claude-plugin/`. From the factory root
(`factory.FACTORY_ROOT`) it lists `scripts/`, `agents/`, `prompts/` and `.claude-plugin/`. In this
repo that is `scripts/`, …, `plugins/factory/prompts/`. It returns `[]` when neither root lies
inside the main checkout, as for a host on the marketplace cache. Checks:
`test_own_paths_are_the_running_plugins_dirs_inside_main` and
`test_own_paths_are_none_for_a_plugin_read_from_outside` (both `portable`). The first fails if a
listed directory is missing or one outside the list (`skills/`, `docs/`, `tests/`) is added.

R2. `hold_causes()` holds a change whose diff against the base touches any path in `own_paths()`,
whatever the change's `guards` hold, `[]` included. The cause is one line that names up to five of
the paths it touched and says why, starting `touches the code this run runs:`. Check:
`test_a_change_to_the_running_code_is_held_whatever_the_guards`. It sets `guards = []`, edits
`plugins/factory/scripts/factory.py` in the change, and fails if that cause is missing. A sibling
test, `test_a_change_outside_the_running_code_is_not_held_for_it`, edits `plugins/factory/README.md`
and fails if the cause appears.

R3. A run whose change edits `plugins/factory/scripts/factory.py` leaves that change `held` with the
R2 cause. It is never named in a `land-check` or `train --begin` argv, and the main checkout's
`plugins/factory/scripts/factory.py` is byte for byte what it was at `--begin`. So every step after
that change's `done` runs the code the run began with. The check is
`test_a_run_never_lands_the_code_it_runs`, the in-process loop through `Steps`, with
`factory.FACTORY_ROOT` pointed inside the scratch main checkout and `guards = []`. It fails today,
because the change reaches `ready` and lands.

R4. `--begin` records, in the run's state (`AUTOPILOT_STATE`, in the git common dir), a sha256 for
every file under the running plugin's own directories, wherever the plugin is read from. These are
the R1 directories, from `FACTORY_ROOT` and from `sdlc_path()`'s plugin root, keyed by POSIX paths
relative to each root. `--begin` writes nothing else: no copy, no file in any tree. Check:
`test_begin_fixes_the_running_codes_digests`. It fails if the digests are missing, if a key isn't
POSIX, or if `git status --porcelain` in the main checkout shows anything after `--begin`.

R5. If the running code's digests differ from the state's, `run_loop()` stops starting things. It
checks after applying each finished step, and once as `--run` starts or resumes. It starts no new
step, wave or train, and runs `train --cancel` once when a train is under way. Once the steps in
flight end, the run ends with the reason `the plugin's own code changed under the run: <files>`,
naming up to five changed, added or removed files. Check: `test_a_run_ends_when_its_code_changes_under_it`.
Its stand-in edits a file under the patched plugin root between two steps. The test fails if a
later step starts, or if the reason is missing from `--summary` and `summary.md`.

R6. A state with no digests is never checked against them, and that run takes the same steps it
does today. This covers a run begun before this change landed. Check:
`test_a_run_begun_without_digests_runs_as_before`.

R7. A run that touches none of its own code, and runs while that code doesn't change, takes exactly
the steps it takes today. Check: every existing test in `tests/test_autopilot.py` passes, with no
edit other than the docstring of `test_default_guards_hold_the_sensitive_paths`. That docstring
stops claiming the default guards are what keep the running code from landing.

R8. `--preview`'s `shown` gets one line under *Budgets*. With `own_paths()` empty, it says the
plugin is read from outside this repo, which no landing changes. Otherwise it names the paths and
says they are held whatever `guards` says, and that the run ends if they change under it. The
WAIT's question (`preview_question()`) is not changed. Checks: `test_preview_names_the_code_the_run_never_lands`,
plus the existing `test_the_skill_quotes_the_preview_question`, which fails if the question changed.

R9. The docs say the running code is held whatever `guards` holds. This covers the README's *What
it holds*, the hold list in `plugins/factory/skills/autopilot/SKILL.md`, AGENTS.md's autopilot
paragraph, and `_default_guards()`'s docstring. The README's `guards` parenthesis no longer says it
is what keeps "the code that runs the rest of the run" from landing unseen. Check:
`test_the_docs_hold_the_running_code_whatever_the_guards`. It fails if either the README or the
`SKILL.md` lacks the phrase `whatever \`guards\``, or if the old clause still follows the guards'
parenthesis.

## Design

**What a run's own code is.** The design starts from what a step actually reads, checked in the
code:

- **The steps.** Each one is `factory.FACTORY_SCRIPT` (`autopilot.py:590`, `run_step()`), which
  loads `landing.py`, `autopilot.py` and `run_state.py` beside it.
- **The prompts.** They are read from `PROMPTS_DIR`, under `FACTORY_ROOT` (`factory.py:6628`).
- **`sdlc.py`.** It is the one `sdlc_path()` finds (`factory.py:6698`), the clone's when the plugin
  is read in place. It loads its sibling modules, scaffolds from `templates/` (`new`, and the
  intent-writer's `_intent_template()`), and resolves an unset process or review doc to `guide/`.
- **The agents.** Their definitions come from `plugins/factory/agents/` through `claude --agent
  sdlc-factory:<name>` (`factory.py:6388`, `6542`). Each session also fires the plugin's hook
  (`hooks/hooks.json`, `sdlc.py update --hook`).
- **The manifests.** `.claude-plugin/` decides what loads and which version `sdlc_path()` accepts.

No agent a run starts has a `Skill` tool (every `tools:` line in `plugins/factory/agents/`). The
loop runs no skill, and the core `agents/` run only behind ship's and retro's skills. So `skills/`
and the core `agents/` are left out, along with docs, tests and evals, which no step executes.

**`own_paths(main)`** takes the factory root, `FACTORY_ROOT`, and the `sdlc` root, `FACTORY_ROOT.parents[1]`
when it holds `scripts/sdlc.py`, which is `sdlc_path()`'s in-place layout. It resolves each root
and the main checkout, and keeps each root that lies inside the main checkout. For each kept root
it returns that root's R1 directories, prefixed by the root's path relative to the checkout, as
POSIX with a trailing `/`, so `factory.risk_paths()` reads each one as "everything under". For a
cache install both roots are outside the checkout, and the list is empty.

**The hold.** `hold_causes()` adds `factory.risk_paths(changed, own_paths(main))` to the diff check
it already makes for `mine["guards"]`, as a cause of its own. Setting `guards` never removes this
hold, and the summary and `escalations.md` say why, through `hold()`'s note as today. `finish()`
already runs `hold_causes()` before `stage: test`, so a held change never reaches `ready`,
`land-check`, `ship` or `close`. That also means none of `sdlc.py`'s handoffs to a change's own
code runs for it: `_own_script()` only triggers for a branch that edits `scripts/`, and the
`preflight` and `ship` calls that would trigger it only happen at landing.

**The digests.** `code_digests()` hashes every file under the R1 directories of both roots, wherever
they are: `read_bytes()` and sha256, keyed by `"sdlc/<posix rel>"` and `"factory/<posix rel>"`.
`--begin` stores the result in the state as `code`. `code_changed(state)` returns the keys whose
digest differs, appeared or went. It returns `[]` when the state has no `code`, which covers R6.

In `run_loop()`, the check sits beside the cancel-file check. On the first difference it sets
`state["code_changed"]`, and from there it acts as a cancel does: `train --cancel` once if a train
is running, and nothing new starts. `end_reason()` gives that reason ahead of the others. The check
runs after each finished step is applied, and once before the first `starts()`, so a resumed
`--run` on changed code starts nothing. With the hold in place, the run's own landings never
trigger it. It fires only for something outside the run: a landing by hand, an edit in the main
checkout, or a `claude plugin update`.

**What is unchanged:** `_env()` and `run_step()`, `FACTORY_SCRIPT`, `sdlc_path()`, the train and
its run lock, `--by autopilot` and `autopilot_running()`, and landing through `sdlc`'s own `ship`
and `close`.

### Edge cases

- **The plugin read from a worktree inside the main checkout** (`claude --plugin-dir` on a change's
  worktree). `own_paths()` would name paths under `.claude/worktrees/…`, which no change's diff
  holds, so the hold never fires. The digests still catch an edit there.
- **An unreadable file** under an own directory hashes as missing, so a file that becomes
  unreadable reads as changed. That ends the run rather than running unknown code.
- **Windows.** Keys are `as_posix()`, there is no text-mode write, and the R1 tests are `portable`.

### Boundaries

- **Always:** the change holds a change to the running code whatever `guards` holds, says why on
  the hold, and ends a run whose code changed under it.
- **Asks first:** nothing new. The run's one WAIT is unchanged; `shown` gains one line.
- **Never:** it never copies the plugin, writes into a tree, or changes the train, the landing, the
  `--by autopilot` guard, `guards`' meaning, or any repo's `[review] sensitive`. It never touches a
  run read from the cache beyond hashing files that never change.

## Contracts touched

- **Autopilot's holds** (AGENTS.md, *The factory*: "it holds (`hold_causes()`) what touches
  `[autopilot] guards` … or a reply's `- CONTRACT:`/`- RELAX:` line"). This adds a hold; it
  weakens none. AGENTS.md's sentence gains "or the running plugin's own code" in the same change
  (R9), a context-doc edit, not a policy change.
- **Writes before a WAIT, and state in the git common dir.** `--preview` still writes nothing. The
  digests live in the `AUTOPILOT_STATE` file `--begin` already writes after the yes. There is no
  new file, no pinned copy, and no checkout made dirty (R4).
- **`--by autopilot` is refused to all but the loop's children** (`autopilot_running()`,
  `take_markers()`). The design doesn't touch `_env()`, `run_step()` or the markers.
- **Landing goes only through `sdlc`'s own `ship` and `close`; the train and its run lock are
  unchanged.** Only the existing `train --cancel` is newly reached, from the code-changed path, as
  the cancel file already reaches it.
- **Module line** (`tests/test_modules.py`). `own_paths()`, `code_digests()` and `code_changed()`
  are called only from `autopilot.py`, so they live there, reading `factory.FACTORY_ROOT` and
  `factory.sdlc_path()` through the binding. Nothing is evaluated at load.
- **`factory.py` never imports `sdlc.py`.** Hashing `sdlc`'s files reads bytes and never imports
  them.
- **The scripts run on Windows.** Paths are POSIX in the state and in what's shown, `read_bytes()`
  needs no encoding, and the pure tests are marked `portable`.
- **In this repo, `close` hands itself to main's and the merged script, and `ship` to the change's
  own** (`_handoff()`, `_own_script()`). This stays untouched. The hold is what keeps them from
  running unseen code in a run, since a change that edits `scripts/` never reaches them.

No invariant needs to change.

## Alternatives rejected

- **Pin a copy at `--begin` and run every step from it.** Everything in `factory.py` derives from
  `__file__` (`FACTORY_ROOT`, `PROMPTS_DIR`, `FACTORY_SCRIPT`, `sdlc_path()`), so a copy of the tree
  would carry the scripts and prompts. It still fails on two counts:
  1. **The agents.** `claude --agent sdlc-factory:<name>` (`factory.py:6388`, `6542`) loads the
     definition from the plugin as Claude Code has it registered: the clone, read in place.
     Reaching a copy would mean loading a second plugin under the same name in each session.
     Nothing in the repo does that and nothing here could test it.
  2. **`sdlc.py` in this repo hands itself off by design.** `close` re-runs as main's
     `scripts/sdlc.py` and then the merged one (`closing.py:760`, by path from the main checkout).
     `ship`, `preflight`, `base`, `resolve` and `gate` re-run as the change's own `scripts/`
     (`sdlc.py:5714`). The factory's `_sdlc()` removes `SDLC_OWN_SCRIPT` on purpose
     (`UNSET_FOR_SDLC`). A pinned `sdlc.py` would hand straight back to live code at the first
     close, unless those handoffs were turned off under autopilot, which changes a contract
     AGENTS.md states.

  Even working, a pin would land the plugin's own code unseen, which is what the guards' sentence
  promises against.
- **Add the own paths to `_default_guards()`.** A repo that sets `guards` drops the defaults, so
  the promise would again depend on a repo's list. The intent asks for "whatever `guards` says".
- **List the exact modules each step loads** (say `scripts/sdlc.py`, `closing.py`, `retro.py`, but
  not `board.py`). A hand-kept list goes stale with the next module. Whole directories over-hold a
  little and never under-hold.
- **Refuse `--begin` where the plugin is read in place.** That rules out this repo's own bounded run
  (M25) for good, when holding only the self-touching changes costs those changes alone.
- **Only the digest check, no hold.** The run would land a factory change and then end itself at
  the next step: still mixed versions for the steps in flight, and the change landed unseen.
- **Change `preview_question()`.** The skill quotes it word for word
  (`test_the_skill_quotes_the_preview_question`). The `shown` line is enough for the yes to see it.

## Verification

```bash
uv run --group dev pytest tests/test_autopilot.py -q -n auto
uv run --group dev pytest tests/test_modules.py tests/test_windows.py tests/test_skills.py -q -n auto
uv run --group dev pytest -q -m portable
./check.sh
```

Healthy: every test passes, the new ones from R1–R9 included. `./check.sh` ends green, with ruff,
the format check, pytest and `claude plugin validate --strict` all clean.

The person's checks, which no requirement rests on:

- In this repo, run `factory.py autopilot --preview` and read the new *Budgets* line. It should
  name `scripts/`, `templates/`, `guide/`, `hooks/`, `.claude-plugin/` and
  `plugins/factory/{scripts,agents,prompts,.claude-plugin}/`.
- On the next bounded run (M25), a seed that edits the factory should show `held: touches the code
  this run runs: …` in `escalations.md` and the summary.

