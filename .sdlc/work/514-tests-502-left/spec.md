---
id: 514
slug: tests-502-left
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 514 — The tests 502 left: a seed's preview, the docs reviewer's prompt, and the board's page-text tests · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Facts checked in the code before designing:

- `cmd_seed_start()` words the question with `_sensitive(main, base)`. Its preview comes from `seed_preview()`, which ends with `build_preview(start, check)` and passes no `sensitive`. So `DOCS_ROUND_CLAUSE` (`", plus one docs-only round"`) can be in the question and never in the preview.
- `cmd_agent()` adds `docs_prompt(root, base)` to the prompt only when `role == "docs" and task in ("review", "land-review", REASK, "land-reask")` and a base exists. The prompt then reaches `_claude(argv, root)` as the argument after `-p`. About twenty tests already stand in for `factory._claude` to read that argv.
- The board's node harness, `_run_cards()`, runs `h()`, `svgEl()` and the page's `// ---- cards` … `// ---- end cards` section. `_render_markdown()` runs `h()` and the `// ---- markdown` section. `render()`, `poll()`, `paint()`, `show()`, `say()`, `trapTab()`, `columnOrder()` and the collapse and theme code sit outside both sections. Node tests in `tests/test_board.py` are marked `@needs_node`, and none of them is `portable`.

R1. A seed's preview names the docs-only round whenever its question does. `cmd_seed_start()` passes `seed_preview()` the same base-branch `[review] sensitive` list it gives `seed_question()`. `seed_preview()` takes it as a keyword, `sensitive`, defaulting to `()`, and passes it to `build_preview()`. Check: `test_a_seeds_preview_names_the_docs_round_its_question_names` in `tests/test_factory_seed.py`. It sets up a Tier 1 seed on a host whose base branch sets `[review] sensitive = ["src/auth/"]`, with the default rounds (3 full, 2 light). It runs `cmd_seed_start(…, "build")` and asserts that the question holds `plus one docs-only round` and that the preview's `Rounds:` line reads `…; light, up to 2 (…), plus one docs-only round; at most N agent runs`. Without the argument, it fails on the preview.

R2. A seed's preview and question also agree when the round can't be taken. The same test, parametrized, covers a base with no `sensitive` list, and a base whose `[light] rounds` equals `rounds` (`_docs_round_can()` false). In each case neither the question nor the preview holds `docs-only round`. The test asserts that the clause is in the preview exactly when it is in the question, so it fails if either one names the round without the other.

R3. Each task that reviews gives the docs reviewer's session prompt the docs text. Check: `test_the_docs_reviewers_session_prompt_names_its_docs` in `tests/test_factory_docs.py`, parametrized over `review`, `land-review`, `reask` and `land-reask`. The base branch sets `[docs] context = ["AGENTS.md"]`, and line 2 of `AGENTS.md` names `src/old.py`. The change renames that file to `src/new.py`. The test runs `cmd_agent` with role `docs` through a stand-in `_claude` that records argv. It asserts that the argument after `-p` ends with the literal ` Docs: AGENTS.md. Stale lines: AGENTS.md:2 names src/old.py, renamed to src/new.py.`, a string written in the test and never built by calling `docs_prompt()`. The `review` case runs the real `_task()`. The other three cases may stand in for `_task()`, as `tests/test_machine.py`'s `_agent_task()` does for `land-review`, where the task's preconditions would otherwise need a full run built. The test fails if the `prompt += docs_prompt(...)` line is deleted, or if any of the four tasks leaves `reviewing`.

R4. Only the docs reviewer gets that text. The same test runs `review` with role `code` on the same change and asserts that its prompt holds no ` Docs: ` and no `Stale lines:`.

R5. Every board test that reads the page has one verdict in the change's notes. The change's `notes.md` holds a section `## Board page-text tests` with a table, one row per test. The rows cover every `def test_` function in the base branch's `tests/test_board.py` whose body holds `board.html` or calls `_page_parts(`. Each row gives the test's name, one verdict and its detail. The verdict is one of `rewritten`, `kept: contract`, `kept: outside the harness` or `removed`. No row is a `- [ ]` or `- [x]` line, so neither `carry` nor the landing reads one as an item. Check: the `checks.md` section `## Every board page-text test has a verdict`. It reads the base branch's file with `ast` and fails on a matching test with no row, on a row naming no such test, and on a row whose verdict isn't one of the four.

R6. A rewritten test runs the code its claim is about. A row marked `rewritten` names a test that, in the change's file, calls `_run_cards(` or `_render_markdown(` and asserts on the nodes or values the call returns. The text assertions it had on that function are gone, not kept beside the new ones. When part of such a test still reads the page, the row says `kept part:` and gives that part's own verdict and detail, under the same rules as a whole row. Check: the same `checks.md` section, which fails on a `rewritten` test that calls neither harness, or that still reads the page with no `kept part:` in its row. The gate runs the tests themselves.

R7. Each rewrite is shown to fail on a mutation of the line it protects. A `rewritten` row holds `mutation: <function>: <the line deleted or inverted> → <the assertion that failed>`. The builder recorded it by making that edit to `scripts/board.html` in its worktree, running that one test, seeing it fail on its assertion, and putting the line back, as `docs/CONTRIBUTING.md`'s *A test that can fail* describes. Check: the same `checks.md` section, which fails on a `rewritten` row with no `mutation:` holding `→`. R10 checks that every mutation was put back.

R8. Each kept or removed row says why.
- A `kept: contract` row names the contract the text is. That can be AGENTS.md's *The board* rule that every node is built with `textContent`, never from a string of HTML, or that nothing is loaded from outside. It can be a CSS declaration, which node can't lay out. It can be static markup in the page's HTML that no function builds. Or it can be a label that a named doc or skill quotes.
- A `kept: outside the harness` row names the function or functions outside the cards and markdown sections that its assertions read.
- A `removed` row names a test that still fails when the rule breaks. The named test exists in the change's file, and the removed one doesn't.

Check: the same `checks.md` section, which fails on an empty detail, on a `removed` test still in the file, and on a named test that is missing from the file.

R9. A test that ran on Windows keeps its Python assertions there. Some base-branch tests marked `portable` are kept by name. Each one is still marked `portable` in the change's file, unless its row says `node only` because every assertion it keeps runs under node. Its node runs move to a `@needs_node` test that replaces the text check, the file's convention for node tests. Check: the same `checks.md` section.

R10. The board's page is unchanged. `scripts/board.html` has no diff against the change's merge base with the base branch. Check: the `checks.md` section `## The board's page is unchanged`.

R11. Leftover page-text tests reach the person as one undone item. When any row is `kept: outside the harness`, `notes.md` also holds one unticked `- [ ]` line below the table. The line gives the number of those tests and points to the table. Ship or the landing then asks the person to carry it to a seed or drop it, as 502's own leftovers were carried. Check: the same `checks.md` section, which fails when there are such rows and no `- [ ]` or `- [x]` line in `notes.md` names `outside the harness`.

## Design

**The seed's preview (R1, R2).** The code change is one keyword on `seed_preview()` and one argument at its one call in `cmd_seed_start()`. The preview's `build_preview(start, check)` becomes `build_preview(start, check, sensitive=sensitive)`. The call passes the list the question is worded from. That is `_sensitive(main, base)`, which the function already reads for the question and the hold's `run_digest()`, and the builder may bind it to a local once. `build_preview()` already names the docs round from `sensitive and _docs_round_can(start)`, the rule `run_clauses()` words the question by. So the two now share one rule and one input, as a change's `start` has done since 210. The default `()` keeps every other caller as it is, the seven test calls in `tests/test_factory_seed.py`, `tests/test_factory_depth.py` and `tests/test_holding.py` included. The held seed and the Fable offer get the same preview, because both reuse `out["preview"]`. `shown` hashes the drafts, ids, setup, `hold_only` and notes, never the preview's text (499 R7). So `open-seed`'s check of what the yes saw doesn't change.

The test builds its host with `_seeded(tmp_path, capsys, tier=1, config=…)`. The config holds `[review] sensitive`. Tier 1 needs no spec draft. The equal-rounds case writes `.sdlc/factory.toml` with `rounds` and `[light] rounds` equal. Like its neighbours, the test is `@needs_uv`.

**The docs reviewer's prompt (R3, R4).** The test works at the `cmd_agent` level, with `monkeypatch.setattr(factory, "_claude", …)` recording argv and replying `VERDICT: PASS`. That is the pattern of `tests/test_factory_agent.py` and `tests/test_machine.py`. The change renames `src/old.py`, a path outside `tests/`, so the docs review joins by clause (e). It runs `_build_report(root, 1)` so a round exists. For `review`, the real `_task()` builds the prompt, so the case covers the prompt's whole assembly. For the landing and reask tasks, `_task()` is stood in to return a fixed head (`"Review it."`) and a target under the change's folder. The rule under test runs after `_task()`, so standing in for it hides nothing the test claims. The expected text is written out in the test. It comes from `test_the_prompt_names_the_docs_and_their_stale_lines`'s fixture shape, so the test doesn't compare `docs_prompt()` with itself.

**The board's page-text tests (R5–R11).** The set of tests is fixed mechanically by R5's rule, not by the uncommitted audit. The rule takes every `def test_` in the base branch's `tests/test_board.py` whose body holds `board.html` or calls `_page_parts(`. That is about 55 tests, more than the audit's ~38. The extra ones are tests the audit judged sound, such as contract pins and 502's own R5 and R9 tails. Those still get a row, so the table accounts for every test that reads the page. The builder works through them by section of the page, cards first, then markdown, then the rest. For each one it names the line of page code the test protects and decides:

- **Rewritten.** The claim is about a function in the cards or markdown section. The test runs it through `_run_cards()` or `_render_markdown()`, unchanged, and asserts on what it builds. A card's badge, for example, is asserted by `_text(_run_cards("input.map(card)", [...]))` and the node's class, never by a regex over `card()`'s source. One harness call per test builds every input it needs, as `input.map(card)` and `[a(...), b(...)]` already do. Each call is one node process, so this keeps the suite's added time to what the rewrites need. Likely cases are `test_the_gate_badge_is_built_as_text`, `test_the_rebasing_badge_is_built_as_text`, `test_the_page_says_unattended_only_from_the_lock`, `test_rounds_are_labelled_b_and_landings_l`, the page tails of `test_an_early_stop_shows_on_the_card`, `test_a_card_counts_acceptance_and_its_last_run` and `test_the_gate_badge_names_its_command_and_result`, and `test_a_card_says_what_it_needs_once`'s assertions on `card()`.
- **Kept: contract.** The text is the behaviour, with no function between them. Examples are `test_the_page_is_self_contained_and_never_parses_data_as_html` (AGENTS.md, *The board*), the CSS rules (`test_a_long_next_step_wraps_inside_its_card`, `test_a_column_subtitle_sits_under_its_heading`, `test_a_rendered_heading_never_outranks_the_drawer_title`, `test_no_column_key_is_a_class_the_page_styles_on_its_own`) and the static markup in `test_aria_live_sits_on_the_status_line_alone`.
- **Kept: outside the harness.** The claim is about `render()`, `poll()`, `paint()`, `show()`, `say()`, `trapTab()`, `columnOrder()` or the collapse and theme code, which the harness doesn't load. Likely cases are `test_needs_you_and_stalled_lead_at_every_width`, `test_the_open_drawer_keeps_tab_inside_it`, `test_a_rebuild_puts_focus_back`, `test_only_a_markdown_file_is_rendered`, `test_the_focus_trap_skips_a_hidden_node`, and 502's own `poll()` tail in `test_a_board_that_wont_reload_says_so_on_the_page`. These stay as they are, and R11 puts them in front of the person.
- **Removed.** Another test already fails when the rule breaks, named in the row.

These lists are the spec's reading of the file. The table decides each test, and the `checks.md` sections hold the table to R5–R11.

A test that mixes assertions on `board.py`'s output with a page-text tail keeps the Python part where it is, `portable`. Its tail becomes a `@needs_node` test that replaces the text check (R9). Each mutation in R7 is made and undone in the builder's own worktree, and R10's section proves none was left.

**Boundaries.**
- The change always edits only `plugins/factory/scripts/factory.py` (`seed_preview()` and its call), `tests/test_factory_seed.py`, `tests/test_factory_docs.py`, `tests/test_board.py`, and its own `notes.md` and `checks.md`.
- It asks first before extending either node harness, before marking any node test `portable`, and before splitting the board work out.
- It never edits `scripts/board.html` or any other code, never adds a rule or a field, never commits the audit file, and never removes a test without naming the test that pins its rule.

## Contracts touched

- **The build question and its preview agree (210).** `build_preview()`'s docstring says the docs round is named where the question names it. The seed path broke that, and R1 brings it inside the rule by the same `_docs_round_can()` and the same base-branch list. Nothing that a yes approves changes. The run, `run_digest()` and `shown` are as they were, and only what the preview says of that run is now complete.
- **A skill's WAIT (process doc, *Always Tier 2*).** The seed build question's preview is the text the WAIT shows. This change makes it say what the question already said, and leaves what the yes approves and when it is asked as they are. The change is Tier 2 already.
- **Writes before a WAIT: the seed path.** `start`'s one write is still `shown`, with the same keys and inputs. No new write is added.
- **The board builds every node with `textContent`, never from a string of HTML (AGENTS.md, *The board*).** The page isn't edited (R10). The tests that pin this rule are the `kept: contract` rows R8 names, and they stay.
- **The scripts run on Windows (`tests/test_windows.py`).** A test that must pass on Windows is marked `portable`. The page's script has no platform branch, and node tests in this file are `@needs_node` and not `portable`, so a text check that becomes a node run leaves the Windows job, as 502's did. R9 keeps every Python assertion of a `portable` test on Windows.
- **Only the builder runs `checks.md`, and agents that judge have no Write.** The R7 mutations are the builder's, made in its worktree and undone. The `checks.md` sections are read-only commands (`git diff`, `git show`, a Python read with `ast`), so `accept` can run them.
- **Nothing about a project or a workspace (`tests/test_nothing_local.py`).** The test data stays neutral (`keep-drafts`, `src/auth/`, `src/old.py`).

No invariant needs to change.

## Alternatives rejected

- **Make `sensitive` a required argument of `build_preview()` and `seed_preview()`.** This is the subtraction: with no default, a caller can't leave it out, which would have caught this bug. It was rejected for two reasons. It edits seven test calls and the signatures of two functions, beyond the intent's one argument to one call. And R2's agreement test already fails on the same omission at the one seed call site. If you want the guard anyway, it is a small follow-up.
- **Factor the docs prompt's assembly into a function that both `cmd_agent` and the test call.** That is a code edit the intent rules out, and it would leave `cmd_agent` calling the factored function untested, the same gap one level up. Standing in for `_claude` is the suite's existing way to read a session's prompt.
- **A permanent suite test that fails on any page-text read in `tests/test_board.py`.** That would be a new rule the intent doesn't ask for, and the contract pins read the page on purpose. The table and its `checks.md` section settle this change's tests without binding later ones.
- **Extend the harness to load `render()`, `poll()` or `trapTab()` under a fuller stand-in DOM.** The intent allows node only through the harness the file already has. Those functions reach `$`, `document`, `window`, `fetch` and `localStorage`, so they would need a new stand-in. They are listed (R8) and carried to you (R11) instead.
- **Delete the page-text tests the audit named.** That would drop the contract pins, the `textContent` rule among them, and would leave the unrewritten ones with no record of why.
- **Split the board work into its own change, or one change per section of the page.** Each split edits the same `tests/test_board.py`, so a train would conflict on it and the harness work would be repeated. The plan orders the work by section instead.
- **Take the audit's ~38 as the list.** The audit file is uncommitted, so no check could read it. R5's rule is mechanical and covers a superset of it.

## Verification

- `./check.sh` passes: ruff, the formatter check, pytest across the cores, and `claude plugin validate --strict`.
- `uv run --group dev pytest tests/test_factory_seed.py -q -k docs_round` passes. With the new `sensitive=` argument removed from `seed_preview()`'s `build_preview()` call by hand, it fails on the preview's assertion.
- `uv run --group dev pytest tests/test_factory_docs.py -q -k session_prompt` reports four docs cases and the code case passed. With `prompt += docs_prompt(root, base)` deleted, all four docs cases fail.
- `factory.py accept` runs both `checks.md` sections, and they exit 0.
- `node --version` prints a version where the gate runs. Without node, the rewritten tests are skipped, not passed, so a gate on a machine with no node checks less than before. That is yours to keep in mind for the CI image.
- Yours to run, as a person: `uv run --group dev pytest tests/test_board.py -q --durations=20` on the base branch and on the change. The file's total should grow by about one node start for each rewritten test, at most. Spot-check two `mutation:` rows by making the edit, seeing the named test fail, and running `git checkout -- scripts/board.html`. After the push, look for CI's Windows job going green.

