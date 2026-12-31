---
id: 795
slug: guide-file-names-the-process
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 795 — Setup's guide file says changes go through the process · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Taken as given, each checked in the code: `readiness`'s `context` item (`cmd_readiness()`) checks only that a file in `docs.context` exists. `land_unchosen()` and `direct_unchosen()` are the pattern for a question the hook can afford to check: one file read through `_config_data()`, no git and no network, read by both `readiness` and `setup_nudge()`. `setup_nudge()` adds nothing while the record is current, so "points to setup once" means "after the update that adds this, until setup records again". `setup/SKILL.md` is exactly 150 lines, the limit `test_setup_s_skill_stays_under_its_budget` sets, so it can't gain a line. Uninstall's mentions are line-based (`MENTIONS_RE`, in `uninstall_plan()`). This repo's `AGENTS.md` doesn't name `/sdlc:intent`, and its `docs.context` includes `README.md`, which does.

R1. `guide_passage(root)` in `scripts/sdlc.py` returns `{present, target, declined, text}`, and reads files alone: `tests/test_readiness.py::test_the_passage_check_reads_files_alone` patches `sdlc.subprocess.run` to raise, as `test_an_unchosen_land_keeps_the_nudge_until_setup_records` does, and fails if it runs git.

R2. `present` is the path of the first guide file with a line naming `/sdlc:intent`, else null. The guide files are `docs.policy`, `CLAUDE.md`, `.claude/CLAUDE.md` and `AGENTS.md`, plus, for a file whose non-blank lines are all `@path` imports, each file it imports. An import is resolved from the importing file's folder, followed one level deep, and ignored when it is absolute, starts with `~` or resolves outside the repo. `test_what_counts_as_the_passage` is a table that fails on any of these rows:
- a guide naming only `.sdlc/SDLC.md` is absent;
- the passage reworded in the repo's own words, still naming `/sdlc:intent`, is present;
- `README.md` naming `/sdlc:intent` while listed in `docs.context` is absent;
- `.claude/CLAUDE.md` holding only `@../AGENTS.md`, with `AGENTS.md` naming it, is present;
- an import of `../../outside.md` is never read.

R3. `target` is the one file a proposal goes in, never also a `CLAUDE.md` that only imports it. It is the first match of:
1. `docs.policy`, when it is a guide file or a file a guide file imports, and holds more than imports;
2. the first of `AGENTS.md`, `CLAUDE.md`, `.claude/CLAUDE.md` that exists and holds more than imports;
3. the first file an import-only guide file names;
4. `AGENTS.md`, which setup creates.

`test_the_passage_goes_in_the_file_that_holds_the_guide` fails if any of these cases gives another file: a `CLAUDE.md` holding only `@AGENTS.md`; this repo's layout (`.claude/CLAUDE.md` holding `@../AGENTS.md`); `CLAUDE.md` alone with content; no guide file; `CLAUDE.md` holding only `@docs/GUIDE.md`.

R4. `text` is the constant `GUIDE_PASSAGE` with `{process}` filled from `docs.process`. `test_the_passage_names_the_configured_process_doc` fails if any of these breaks:
- with `docs.process = "docs/PROCESS.md"`, the text names `docs/PROCESS.md` and not `.sdlc/SDLC.md`;
- it names `/sdlc:intent` and `Tier 0`, and never `/sdlc-factory:`;
- appended to its `target`, it makes `guide_passage()`'s `present` that file.

R5. `[docs] guide_passage` is a boolean key with a default of `true`, in `CONFIG_KEYS` and `BOOL_KEYS`, and shown in `config`'s `docs` JSON. With `false`, `declined` is true. A value that isn't a boolean gets `docs.guide_passage must be true or false`. `test_a_declined_passage_is_an_answer` fails if any of these breaks. `tests/test_factory_docs.py::test_reference_names_every_docs_key` fails until `docs/REFERENCE.md` names it.

R6. The policy-doc rule (`AGENTS.md` when there is no `CLAUDE.md` and the host named no policy) is split out of `_resolve_docs()` into one helper, which `_resolve_docs()` and `guide_passage()` both call. `tests/test_config_resolution.py` keeps passing on the rule as it stands. `test_the_passage_reads_the_policy_as_config_does` fails if `guide_passage()` reads another policy doc than `load_config()` resolves for the same tree.

R7. `readiness` has a `passage` item and a top-level `passage` object (`guide_passage()`'s dict):
- `missing` while `present` is null and `declined` is false, with a detail naming `target`;
- `ok` with `present`'s path, or `ok` with "left out: `docs.guide_passage = false`".

`complete` is false while the item is `missing`, and the `context` item stays as it is. `test_a_guide_without_the_passage_is_not_complete` fails if a repo complete in every other way reads `complete` true with no passage, or false once it has the passage or the key.

R8. `setup_nudge()` treats the passage as it treats `land_unchosen()`: with a record older than the plugin and nothing else to draft, a missing passage keeps today's line (`set up with <v>, the plugin is <v>  /sdlc:setup`), with no new wording. A present or declined passage, or a current record, leaves none. `drift_pending()`'s, `setup_nudge()`'s and `cmd_readiness()`'s docstrings name the shared rule. `tests/test_setup_lifecycle.py::test_a_missing_passage_keeps_the_nudge_until_setup_records` fails if any of those breaks.

R9. Uninstall's `mentions` lists each non-blank line of the passage, the way setup renders it, found in a policy or context doc, besides the `MENTIONS_RE` lines it lists today. `test_uninstall_lists_the_passage_s_lines` fails if the passage's heading or any of its lines is missing from `mentions`.

R10. `setup_writable()` includes `guide_passage()`'s `target`, so `setup-commit` can commit the passage in an imported guide outside `docs.context`. `test_setup_may_commit_the_passage_s_target` fails if `setup-commit --check docs/GUIDE.md` refuses it in a repo whose `CLAUDE.md` holds only `@docs/GUIDE.md`.

R11. The `set-up` case's fixture (`evals/fixtures/set-up/change/AGENTS.md`) holds the passage. Any test fixture that asserts `complete` gains the passage or the key, so `tests/test_evals.py::test_the_set_up_fixture_is_complete` and `tests/test_setup_lifecycle.py`'s `complete` assertions still pass.

R12. `skills/setup/drafts.md` changes in two places, and the `checks.md` section *Setup drafts and asks about the passage* exits non-zero until both are there:
- **Step 2** asks, whenever `readiness`'s `passage` item is `missing` (a first setup included), "Should `<passage.target>` say that changes here start with `/sdlc:intent`? (yes / no)". It shows `passage.text` above the question and proposes yes. A no drafts `guide_passage = false` under `[docs]`, with a comment saying it was asked at setup. The question approves nothing. Step 6 says which answer was given.
- **Step 3**'s guide bullet drafts `passage.text` into `passage.target`: as its own section of a new `AGENTS.md`, or as a diff to an existing file. It is never written also into a `CLAUDE.md` that only imports it, never proposed again while `present` is set, and any rewording keeps `/sdlc:intent`.

`setup/SKILL.md` gains no line: `test_setup_s_skill_stays_under_its_budget` fails otherwise.

R13. `docs/REFERENCE.md` says what the passage is, where it goes, what counts as having it, the `passage` readiness item, the `docs.guide_passage` key and its `false`, and uninstall's listing: in its `[docs]` example and in *The docs*, beside **AGENTS.md**. The `checks.md` section *The reference names the passage* fails until it does.

R14. This repo's own `AGENTS.md` holds the passage as setup renders it, with `.sdlc/SDLC.md`, outside *Architecture*. The `checks.md` section *This repo has the passage* runs `sdlc.py readiness` here and fails unless the `passage` item is `ok`. `tests/test_feature_map.py::test_agents_md_fits_100_columns` and `test_agents_md_architecture_stays_a_map` keep passing.

R15. `docs/FEATURES.md` has a `guide passage` entry (`Specified: docs/REFERENCE.md`, `Depends on: /sdlc:setup`). The `checks.md` section *The feature map names the passage* fails without it, and `test_the_feature_map_points_at_real_things` checks the entry's targets.

## Design

**The passage.** `GUIDE_PASSAGE` is a constant in `sdlc.py`, wrapped to 100 columns:

    ## Changes go through sdlc

    A change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and
    opens it as a change. Only a Tier 0 change (a typo, a comment, formatting) goes without, and
    `{process}` has the tiers. Asked for work with no word about the process, offer `/sdlc:intent`
    first, and go without it only when told to.

It names `/sdlc:intent` alone, which works with the factory on or off. The process doc is named by the path the config gives. The last sentence covers the case that went wrong: a plain request.

**`guide_passage(root)`.** It sits beside `land_unchosen()` and reads only files:
1. Read the config through `_config_data()`, apply it to a copy of the defaults with `_apply_config()` (pure), and take the policy doc from the helper R6 splits out of `_resolve_docs()`. No `load_config()`: that resolves the base branch through git, and the hook can't afford it.
2. Build the guide-file list: `docs.policy`, `CLAUDE.md`, `.claude/CLAUDE.md`, `AGENTS.md`, without repeats. Replace each import-only file with the files it imports, by R2's rule.
3. `present` is the first guide file with a line matching `/sdlc:intent(?![\w-])`. `target` follows R3. `declined` is `guide_passage is False`. `text` is the rendered constant.

Paths are compared and returned `as_posix()`, and every read uses `encoding="utf-8"`.

**Readiness, complete, the nudge.**
- `cmd_readiness()` adds the `passage` item after `context` and the `passage` object to its JSON. `complete` already requires every item `ok` or `n/a`, so a `missing` passage keeps it false with no new clause.
- `setup_nudge()`'s `unasked` becomes `land_unchosen(root) or direct_unchosen(root) or passage_unasked(root)`. `passage_unasked()` is `present is None and not declined`.
- The hook (`updates.py`) prints `setup_nudge()`'s line as it does today. It gets no new text and runs no new reader, and no hook is added.
- After an update, `drift` also reports `docs.guide_passage` as a `new` key, as it does for any key added since the record. Setup shows it under `report` with its default.

**Setup.**
- Step 2's question decides what Step 3 drafts; Step 4's WAIT approves the drafts as it does today. A yes drafts the passage into `passage.target`: in full in a new `AGENTS.md`, or as a diff to an existing guide, placed as its own section. A no drafts the `[docs]` line.
- "Change one" at the WAIT rewords the passage in the repo's words. Step 5's `readiness` then shows whether the rewording still names `/sdlc:intent`, as it shows every item written.
- A passage already there, in any words, is `present`, so setup never proposes it again and no update reads it as missing.

**Uninstall.** `uninstall_plan()` renders the passage with the config's `docs.process`. It lists every line of a policy or context doc that matches `MENTIONS_RE` or equals a non-blank line of the rendered passage, after stripping. A reworded passage's `/sdlc:intent` lines are still listed by `MENTIONS_RE`.

**Edge cases.**
- An import-only file whose import is missing: `target` is the imported path (R3, step 3). The import already names that file as the guide, so setup creates it as an addition, never a second guide.
- `docs.policy` set to a file no session loads: it still counts for `present`, as the intent says, but it is never the `target`.
- A config that won't parse: `guide_passage()` reads the defaults, as `land_unchosen()` reads a missing section. `readiness` already reports the config item.

## Contracts touched

- **Setup writes nothing before its WAIT; an existing guide is never rewritten.** The Step 2 question approves nothing. The passage is a proposed addition shown as a diff, and the WAIT and what it approves are unchanged.
- **`readiness`'s `complete` errs towards false.** A missing passage makes it false. A guide that names `/sdlc:intent` anywhere counts as present. The intent sets that rule, so that the host's own words are trusted; a line naming the skill has told a session it exists.
- **`complete` and the nudge share one rule** (`setup_nudge()`'s docstring). Both read `passage_unasked()`, and the three docstrings that state the rule name it (R8).
- **The plugin has one hook** (`test_sdlc_loads_nothing_from_plugins`). No hook is added, and the hook's line is today's.
- **The `setup` case's fixture stays complete** (`test_the_set_up_fixture_is_complete`). Its `AGENTS.md` gains the passage (R11).
- **`setup/SKILL.md` stays within its budget.** It gains no line, and the prose goes in `drafts.md` (R12).
- **`load_config()` is the one resolution of the config, and no reader has its own.** The hook can't afford `load_config()`'s git call. So `guide_passage()` reads the file the way `land_unchosen()` does, and shares the policy rule through R6's helper, never a copy.
- **Setup commits only paths `setup_writable()` allows.** The passage's target is added to that set by name (R10), never the tree whole.
- **Uninstall leaves the context docs alone and lists the lines naming the plugin.** It still edits none, and lists the passage's lines too (R9).
- **Nothing about a project; the scripts run on Windows.** The passage is neutral text. Reads pass `encoding="utf-8"`, and paths are compared `as_posix()`.
- **A prescription says why a fact wouldn't do** (AGENTS.md, *Design rule*). The intent's *Adds or removes* gives the reason: the skills' descriptions didn't stop a Tier 2 change skipping its steps, and other agents never read them.
- **No invariant needs to change.**

## Alternatives rejected

- **A hook, or a line in the update hook, telling every session.** The intent rules it out. It adds the plugin's words to every session, and other agents never see it.
- **Checking all of `docs.context`.** A host may list a README there (this repo does). A README naming `/sdlc:intent` tells no session the rule, so the check would read as complete with nothing changed.
- **Counting a guide that names the process doc's path.** The intent rules it out: a guide can name the file and never say to start with `/sdlc:intent`.
- **Keeping the no in `.sdlc/setup.json`.** That file is the plugin's record, not the host's answers. A person can't see or change the answer there as they can `direct = "none"`.
- **Reading "leave one out" at the WAIT as the no.** Today that answer means "not this run" (a `direct` line left out is offered again). Making it permanent for one edit would change what the answer means.
- **Leaving the wording to `drafts.md` for the model to compose.** The text would vary from run to run, no test could pin that it names the configured path or satisfies its own check, and uninstall couldn't find its lines.
- **A template in `templates/`.** Templates are the shape of files the plugin writes. The passage is a few lines in the host's file, which the host overrides by rewording it in place.
- **Naming `/sdlc-factory:build` when the factory is enabled.** Turning the factory off would make the guide false, and `/sdlc:intent` works either way.
- **The subtraction: changing the `context` item instead of adding one.** `context` says whether a session gets any context. The passage says whether a session gets the rule. They are different answers, and current tests and status rely on `context` as it is. Nothing underneath can be removed to do this job. Making ship or CI refuse unopened work would be a gate, which the intent's constraints forbid.

## Verification

- `./check.sh`: ruff, the format check, `pytest --static`, the suite and both validates all green. In the suite, the new tests R1 to R10 name and `test_the_set_up_fixture_is_complete` pass, and no test is reported as collecting nothing.
- `uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_evals.py tests/test_factory_docs.py tests/test_feature_map.py -n auto --dist worksteal`: all pass.
- `uv run --quiet --script scripts/sdlc.py readiness` in this repo: the `passage` item is `ok`, naming `AGENTS.md`.
- `uv run --quiet --script scripts/sdlc.py accept` through `/sdlc:ship`: the four `checks.md` sections (R12 to R15) exit 0.
- The person's, never a requirement's check:
  - `sdlc.py run-cases` for the setup cases. It is a paid run; the `set-up` fixture should still read as complete there.
  - One `/sdlc:setup` by hand in a scratch repo with an existing guide file, to see the Step 2 question and the diff. Then a second run after a no, to see that it isn't asked again.

