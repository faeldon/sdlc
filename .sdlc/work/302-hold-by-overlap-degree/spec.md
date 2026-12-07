---
id: 302
slug: hold-by-overlap-degree
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 302 — Offer a hold only when an open change's overlap is more than a shared file · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

All tests below go in `tests/test_factory.py`, beside 291's tests of `waits_on()` and `held_question()`, and use its `_host()` and `_open()` fixtures. A test marked `portable` builds no repo.

1. R1. Each wait `waits_on()` returns has a `hold` field, a bool. An `edits` wait also has an `overlap` field: one entry per shared path, with `path`, `added`, `removed`, `lines` (the file's length where the open change forked), `layout_only`, `named` (the symbols the texts name that the file defines), `touched` (the named symbols the open change's diff reaches) and `sensitive`. `change` and `why` stay exactly as they are today (`depends_on`, `edits <paths>`, joined by `; `), so `cmd_seed_start()`'s `"depends_on" in w["why"].split("; ")` reads them unchanged. Test: `test_an_edits_wait_carries_its_overlap`, which fails if any field is missing or if `why` changes.
2. R2. `named_symbols(texts, tracked)` gives the symbols and section names a change's texts name. These are:
   - each backticked span that is an identifier or a dotted name, optionally ending in `()`, taken as its last dotted part with the `()` stripped;
   - each backticked span starting `#`, without the `#`s;
   - each single-asterisk italic span, as a section name.

   A span that `named_paths()` takes as a tracked path is never a symbol. Test: `test_named_symbols_reads_spans_and_never_a_path` (portable). It fails if `` `waits_on()` `` doesn't give `waits_on`, `` `factory.held` `` doesn't give `held`, `*Writing a tracker*` doesn't give that section, or `` `factory.py` `` gives a symbol.
3. R3. `symbol_spans(path, text)` gives each definition in a file's text and the range of lines it covers:
   - In a `.md` file: each heading, from its line to the line before the next heading of the same or a higher level.
   - In any other file: each `def`, `class` or `function` line at any indentation, and each top-level `NAME =` or `NAME:` line. Each runs from its line to the line before the next non-blank, non-comment line indented no deeper than it. So a multi-line literal such as `FILES = [...]` is one span.

   A symbol matches a code span by name. It matches a heading when the heading's text, with `` ` `` and `*` removed, equals the section name (ignoring case) or holds the symbol as a whole word. Test: `test_symbol_spans_cover_defs_assignments_and_sections` (portable). It fails on a wrong end line for a nested `def`, a multi-line assignment, or a `##` section that a `###` heading follows.
4. R4. A named symbol is `touched` in a shared path when the old side of some hunk in the open change's diff lies inside that symbol's span. The diff is `git diff -U0 --no-renames <fork> -- <path>`, run in the open change's worktree, so uncommitted edits count. An insertion (`-a,0`) lies at old line `a`. The span is read from the file as it was at the open change's fork. A path that is untracked at the fork, or deleted, counts as touching every span it had. Test: `test_a_named_function_the_open_change_edits_is_touched`. It fails if an edit inside `named_fn` leaves `touched` empty, or if an edit inside `other_fn` in the same file puts `named_fn` on `touched`.
5. R5. An edit is `layout_only` when the file's text at the fork and in the open change's worktree are equal once every run of whitespace (newlines included) is collapsed to one space. A layout-only path touches nothing. Test: `test_a_rewrap_is_layout_only`. It is the 2026-12-07 agent-file case: the texts name a section of a `.md` file, and the open change rewraps that section. The test fails if `layout_only` is false, or if `hold` is true.
6. R6. **The rule.** A wait's `hold` is true when either of these holds:
   - its `why` holds `depends_on`;
   - one of its shared paths is not `layout_only` and has a symbol on `touched`.

   Otherwise `hold` is false. `sensitive`, the size of the edit and the number of shared paths are shown but never decide. Test: `test_a_hold_is_offered_only_for_the_same_code`. It covers all of the following, and fails on any of them:
   - A file named only as a list entry, whose functions the texts never name, while the open change edits one of them (the 2026-12-07 `evidence.py` case). `hold` is false.
   - A named file where the texts name one function and the open change edits another (the `run_state.py` case). `hold` is false.
   - The rewrap from R5. `hold` is false.
   - The open change edits the named function. `hold` is true.
   - A `depends_on:` wait with no shared path. `hold` is true.
7. R7. `wait_text(w)` words a wait as the question and preview show it. It is `why`, then one measure for each shared path:
   - `+<added> -<removed> of <lines> lines`;
   - then `same code: <touched>`, `layout only`, `mentioned only` (no named symbol is defined there) or `names <named>, untouched`;
   - then `; sensitive` when the base branch's `[review] sensitive` (`_sensitive()`, `risk_paths()`) names the path.

   A wait with no `overlap` falls back to `why` alone. `wait_lines()` and `held_question()` both use it. Test: `test_each_wait_is_shown_with_its_measure`. It fails if any of the four kinds is worded otherwise, or if 291's `test_the_preview_names_each_wait` changes.
8. R8. **When any wait holds,** the question looks like today's. Its clause names each holding wait. `hold.on` holds the holding waits' numbers only. `hold.answer` (`yes, hold until <on> land`) is the first answer and `yes` the second, and `hold.first` is true. Any wait that doesn't hold is named after the clause, with its measure, as an overlap the train absorbs. Test: `test_a_mixed_wait_holds_only_on_the_same_code`. It fails if a non-holding wait's number is in `hold.on`, or if the answers aren't hold first, then `yes`.
9. R9. **When no wait holds** but some exist, `hold` is still given, with `first: false`. The question opens with a clause naming each overlap and its measure, says the landing train absorbs it, and says that typing `hold.answer` holds the change instead (for a seed, the hold still opens the change). Its answers are the plain question's answers in their order, `yes` first. `hold.answer` is on `hold.typed`, and no answer is dropped. The preview opens with a `Waits on:` line for each wait (R7's wording), for a change and for a seed. Test: `test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed`. It covers the change form and the seed form, and fails if the first answer isn't `yes`, if `hold.answer` isn't on `typed`, or if the preview has no `Waits on:` line.
10. R10. Nothing else about a hold changes:
    - `cmd_hold()`, `runs/held.md` and `HELD_RE` with its copy in `factory_records.py`;
    - `HOLDS`;
    - no hold on a `restart`, `upgraded` or `reask` run;
    - a seed's `hold_only` form, which needs a `depends_on:` wait and so always holds;
    - the landing train.

    291's tests stay green. Where they compare a whole `waits_on` entry or the whole `hold` dict, they compare `change` and `why`, and gain `first: true`. Test: `uv run --group dev pytest -q tests/test_factory.py tests/test_factory_seed.py tests/test_train.py`, which fails if any 291 or train test breaks.
11. R11. The rule is stated where it's read:
    - `waits_on()`'s docstring states R6's rule, naming `named_symbols()`, `symbol_spans()` and `layout_only`;
    - the build skill's *What the change waits on* paragraph and its *With a `hold`* paragraph say a hold is first only for `depends_on:` or the same code, and say what `hold.first: false` asks (`yes` first, `hold.answer` taken typed, not offered as an option);
    - the factory README's paragraph on waits says the same.

    Test: `test_the_hold_rule_is_stated_where_it_is_read`. It fails if the docstring, `plugins/factory/skills/build/SKILL.md` or `plugins/factory/README.md` lacks `same code`, or if the skill lacks `hold.first`.

## Design

**Where it lives.** All of it is in `plugins/factory/scripts/factory.py`, in the section *what a build waits on (291)*, beside `named_paths()` and `waits_on()`. Nothing is added to `sdlc.py`, `board.py` or `factory_records.py`. Core never reads `waits_on` or `hold` (core's own `waits_on` in `sdlc.py` and `board.py` reads `depends_on:` alone), and autopilot never asks a hold (`cmd_hold()` refuses one under it).

**What `waits_on()` does now.** It works as today up to `touched`. For each open change it computes `fork = merge-base(base, HEAD)` in that change's worktree, the fork `_changed_paths()` already uses. Then, for each path in `touched`, it reads:
- `git show <fork>:<path>`, the old text and `lines`;
- the file in the open change's worktree, the new text, for `layout_only`;
- `git diff --numstat -z --no-renames <fork> -- <path>`, for `added` and `removed`;
- `git diff -U0 --no-renames <fork> -- <path>`. Only the `@@ -a,b +c,d @@` headers are parsed, never a path from the output: the path is the one passed after `--`, so no path is compared as git writes it (REVIEW.md, *A path compared as text*).

Every call goes through the existing `_git()` and `_git_z()` helpers, which already pass `encoding="utf-8"`.

`named_symbols()` runs once over `texts`, against `_tracked(root, base)`. For each shared path it gives `named` (the symbols `symbol_spans()` finds a definition for) and `touched` (those whose span holds a hunk's old start). `sensitive` is `risk_paths([path], _sensitive(root, base))`, read once per call from the base branch, so a change can't lighten it. `hold` follows R6.

**The question.** `held_question()` splits the waits into holding and not holding.
- **Some hold:** its clause and answers are today's, built over the holding waits. A sentence after the clause names the rest, each worded by `wait_text()`.
- **None hold:** it builds R9's form. The clause comes first, then the plain question with its answers as they were, and `typed` is `[hold.answer]`. A `yes` stays the first answer, and the dialog keeps two to four options.

`hold` gains `first`. `cmd_start()` and `cmd_seed_start()` already call `held_question()` whenever `waits_on` is non-empty on a fresh start. `cmd_start()` passes `waits` to `build_preview()` only when `out["hold"]` is set, and it is now set in both forms, so the preview names every wait either way. `spec_on_release` (a seed's `hold_only`) always has a `depends_on:` wait, so it always takes the first branch, which is unchanged.

**The skill.** Step 2's *With a `hold`* paragraph gains one case. With `hold.first` false, the dialog's options are the question's answers as printed, `yes` first. `hold.answer` isn't an option, but typed in Other it is still the hold, run by Step 3's hold exactly as today. Nothing in Step 3 changes.

**Edge cases.**
- A named directory: each file under it that the open change edits is measured the same way.
- A file whose kind `symbol_spans()` doesn't know (TOML, YAML) has no spans. Its overlap reads `mentioned only` and never holds by itself.
- A file that is new in the open change can't be named, since `named_paths()` keeps only paths tracked on the base.
- A shared path the open change deleted touches every span it had.
- `git show` or `diff` failing for one path (a worktree mid-rebase): that path's measure reads `unread`, and the wait holds. This errs towards asking, never towards silence.

**Boundaries.**
- **Always:** every overlap is shown with its measure, and the person can still type the hold.
- **Ask first:** nothing new. The hold stays the person's answer, behind the same WAIT.
- **Never:** an agent judging overlap, `start` writing anything new, a `depends_on:` wait shown as anything but a hold, or a change to `hold`, `runs/held.md` or the train.

## Contracts touched

- **Mechanism vs judgment** (AGENTS.md). Whether an overlap is "the same code" is decided by the script's rule (R6), stated in `waits_on()`'s docstring. The skill only shows the question it is given, and no skill judges the overlap.
- **`factory.py` never imports `sdlc.py`; core reads only a run's files.** The change stays inside `factory.py`. Core reads none of `waits_on`, `hold` or `overlap`, and `factory_records.py`'s pinned copies (`HELD_RE`) are untouched.
- **The base branch is `trunk`/`base`, never `main` in a git call.** Every new git call takes `base` or the `fork` derived from it.
- **`[review] sensitive` is read from the base branch's config, matched by the script** (`risk_paths()`). It is shown and never decides, and it is read from the base so a change can't edit its own measure.
- **Writes before a WAIT.** `start` gains no write. The seed form's one write, `shown`, keeps its keys. `hold.on` can now be narrower than `waits_on`, but `open-seed` doesn't check `hold`, and `cmd_hold()` still refuses any id that doesn't wait (`dep_states()`).
- **Skills invariants** (`tests/test_skills.py`). The build skill keeps its one WAIT and its `AskUserQuestion` with two to four answers, and only a chosen or typed yes approves. Its new text runs no new command, so no `Bash(...)` rule changes.
- **The scripts run on Windows.** There's no new `subprocess.run` outside `_git()` and `_git_z()`. Paths are git's and stay POSIX. R2's and R3's tests are pure and marked `portable`.
- **A doc's claim the change made false** (REVIEW.md). The factory README's paragraph on waits and the build skill's two paragraphs are rewritten in this change (R11). AGENTS.md doesn't describe the hold rule, so it doesn't change.

No invariant needs to change.

## Alternatives rejected

- **An agent weighs the overlap.** That costs a paid session on every `start`, can't be reproduced, and puts judgment where the mechanism belongs. The rule has to be testable on today's examples.
- **A trial merge (`git merge-tree`) of the two branches.** At `start` the change has no diff of its own yet. Its edits exist only as the names in its intent and spec, so there's nothing to merge.
- **Git's hunk-header function context (`@@ … @@ def f`).** Without a diff driver set in `.gitattributes`, git's default rule matches only unindented lines, so it misses methods and nested defs, and it depends on the host's attributes. `symbol_spans()` reads the file itself.
- **Deciding "only mentioned" from intent and spec sections** (`## Affected`, `## Design`). That makes the script read template headings a host may have renamed (a `TEMPLATE_READS` entry, a breaking read), and this repo's intents carry no `## Affected`. A file the texts name but whose symbols they never name is a rule that needs no headings.
- **A line-count or path-count threshold that holds.** Any number would be arbitrary. A large edit to a function the change never names is still absorbed by the resolver and the reviewers. The size is shown, so the person can type the hold.
- **Dropping a small overlap from the question.** The intent asks to keep it visible, and the person keeps the hold as a typed answer.
- **Re-wording `why`.** `cmd_seed_start()` parses it, and 291's tests and the `Waits on:` lines read it. The measure is a separate field, worded by `wait_text()`.

## Verification

- `./check.sh`: healthy is ruff check and ruff format clean, pytest all passed (R1 to R11's tests among them), and `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q tests/test_factory.py -k "wait or hold or symbol or overlap"`: healthy is every 291 test and every new test passing.
- `uv run --group dev pytest -q -m portable tests/test_factory.py`: healthy is R2's and R3's tests passing, as CI's Windows job runs them.
- **The person's check.** On a day with open changes, run `/sdlc-factory:build <NNN>` on a change whose intent names a file an open change edits.
  - When the open change only rewraps it, or edits a function the intent doesn't name, the dialog should offer `yes` first, with a `Waits on:` line in the preview giving the measure.
  - When the open change edits a function the intent names, `yes, hold until … land` should be first.
  - A dismissed dialog writes nothing.

