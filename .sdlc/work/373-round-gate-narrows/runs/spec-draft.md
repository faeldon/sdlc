---
id: 373
slug: round-gate-narrows
kind: spec
created: 2026-12-14
updated: 2026-12-14
---

# 373 — Make a round gate run what its round changed, and measure what it misses · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-10-9

Facts checked in the code before designing:

- **The caller walk doesn't explain 352's pick.** From `command_parts()` it reaches only `_part_run`, `_reads_a_file` (hop 1), then `_expected_run` and `evidence_problems` (hop 2). Depth runs out there, so `agent` and `verdicts` are never reached.
- **The module docstring is the likely cause.** `evidence.py`'s module docstring names 352 (line 87), so 352 edited it. `_touched()` reads any line of a module docstring as a line outside every definition (`loose`). A loose line sets `starters`, which picks every process-starting test plus every test naming `evidence`.
- **Most of the intent's "rule (e)" is already done.** 348's `bound_modules()` already applies the entry-point rule to modules loaded by path (`test_this_repos_bound_modules`, which lists `evidence.py`).

D1 checks this reading before any rule changes.

1. R1. **A module docstring edit is prose, not module code.** Take a changed line inside a script's module docstring (its first statement, a string constant), where the module's code is the same on both sides once docstrings are removed (`_stripped()`). It counts as a comment line outside every statement does (R10 of 348): it runs the tests `reads_doc()` picks. It no longer runs the tests naming the script's file or stem, and it starts no script's tests. While `reads_live_doc()` holds, it is loose as before. Test: `test_a_module_docstring_edit_is_prose` in `tests/test_round_tests.py`, on the scratch `repo` with a module docstring in `APP`. Editing the docstring picks a `__doc__`-reading test, and picks neither `tests/test_whole.py` nor `tests/test_by_file.py`. Editing the docstring together with an import still picks both. The test fails if a docstring line counts as loose again.
2. R2. **A `command_parts()` change picks the evidence readers, not the suite.** Test: `test_an_evidence_leaf_picks_the_evidence_readers`. `rounds.select_names(ROOT, {"command_parts"}, starters=_starters("plugins/factory/scripts/evidence.py", {"command_parts"}))` must:
   - hold `tests/test_evidence_record.py`;
   - hold no test but `ALWAYS` and those that name, or read in code, a definition in `reach(ROOT, {"command_parts"})` (the same form as `test_a_reference_edit_on_this_repo_is_bounded`);
   - get `False` from `_starters(...)`.

   The test fails if a hub's readers, or every process-starting test, come back into the pick.
3. R3. **The caps hold with every widening fix in.** `test_the_selection_on_this_repo_is_bounded` keeps its six caps at their current numbers or lower, measured with R5–R8 in (D1). It also gains `("command_parts", <measured>)`, which is no more than `evidence_problems`' cap. `PROSE_CAP` holds too. Any cap the widening fixes would push up fails that test.
4. R4. **A file name another tracked path shares matches by its path.** Take a text path whose file name is also some other path's in `git ls-files`. The bare name picks a test only when that test's code does one of these:
   - holds a string constant equal to the path's parent folder name (`"factory"` for `plugins/factory/README.md`);
   - holds a string constant ending in `<parent>/<name>`;
   - joins the name onto a folder `_folders()` places as `**` (a module's `__file__`, a self path).

   A test that won't parse still counts. The full path and `_inner()`'s folder names stay needles as they are, and `lists()` is unchanged. Tests:
   - `test_a_shared_file_name_matches_by_its_path`, on a scratch repo with `README.md` and `plugins/factory/README.md`. For the factory README it picks a test reading `ROOT / "plugins" / "factory" / "README.md"`, one naming `"plugins/factory/README.md"` and one joining `"README.md"` onto a module's `__file__` parent. It picks none that only writes `tmp_path / "README.md"`.
   - `test_the_factory_readme_picks_its_readers`, on this repo. `select(ROOT, ["plugins/factory/README.md"], "HEAD")` holds `tests/test_factory_docs.py` and `tests/test_factory_depth.py`, and holds at most its measured count (from 53).
5. R5. **A helper's parameter is read across modules.** A top-level function in a tests' helper (`tests/*.py` that isn't a test) gets, for its parameters, what a test file's calls pass it. Both `lists()` (through `_scoped_calls()`) and rule (e)'s `_starts()` read these values, on top of what the helper's own module passes. This only adds values. Test: `test_a_helper_parameter_is_read_from_its_callers`, on the scratch `repo`.
   - A helper `tests/list_help.py` with `def md(d): return list(d.glob("*.md"))`, called by a test as `md(ROOT / "skills" / "ship")`, is picked for `skills/ship/SKILL.md`.
   - A helper `tests/start_help.py` with `def go(script): subprocess.run([sys.executable, script])`, called as `go("scripts/app.py")`, counts as starting a script.

   The test fails if either value is dropped.
6. R6. **Rule (e) reads a parameter in the test file itself.** `_starts()` reads a parameter of a test file's own top-level function as the values that file's calls pass it (`_arguments()`), as `lists()` already does. A test with `def _go(path): subprocess.run([sys.executable, path])` called as `_go("scripts/app.py")` is picked as process-starting on a module-level change to `scripts/app.py`. Test: `test_a_starting_parameter_is_read_from_its_callers`. It fails if a parameter's argv still starts nothing.
7. R7. **A passed expression's names are resolved in the caller.** In `_arguments()`, each name in a passed value, not only a value that is itself a bare name, is resolved as follows:
   - by the caller's `_assigned()` values, or by what its own callers pass it, recursively and guarded by `seen`;
   - each resolved name is made readable where the callee evaluates the expression, on top of the callee's own values.

   The four shapes of 2026-12-12-16 join `WIDE_LISTERS`, each with `def _f(d): d.glob("*.md")`:
   - a loop over a local's `iterdir()`;
   - `d = base / "ship"` passed on;
   - `_f(base / "ship")`;
   - `_f(r / "skills" / "ship")`.

   `test_a_listing_it_cant_read_fully_widens` fails if any of them reads as scratch.
8. R8. **`_joined()` past its guard never loses a script or a folder** (nit 2026-12-10-9). Past 256 combinations, `_joined()` returns what it has so far, each side's strings, and a marker its caller names:
   - `"--script"` from `_strings()`, which `_names_script()` reads as starting a script, and which `reads_source()` reads as naming every one of its `paths`;
   - `"**"` from `_folders()`, which `_listed()` reads as any folder.

   Test: `test_a_joined_overflow_still_names_a_script`. With `ROOT` assigned 300 string values, `_strings()` of `ROOT / "scripts" / "app.py"` holds a string `_names_script()` reads true. `_folders()` of `ROOT / "skills" / "ship"` lists `skills/ship/SKILL.md` under `"*.md"`. The test fails if the guard returns the sides alone again.
9. R9. **The corpus is drawn from history by a script that runs only git.** `.sdlc/round-corpus.py` (PEP 723, no dependencies) loads `.sdlc/round-tests.py` by path and runs no command but `git`. It prints the corpus as JSON on stdout: `{"since": ..., "cases": [[change, [definitions], file], ...]}`, sorted. It writes nothing. How it builds the cases:
   - It walks every `Close NNN-slug` commit on the base branch's first-parent line from change `--since` (default `321`, the round check's first).
   - In each one's first parent, it reads the change folder (under `.sdlc/work/`, or `work/` where history used it) for `build/round-*.gate.md` and `build/land-*.gate.md`.
   - It keeps every `## Attempt` whose verdict is `FAIL`, and every `tests/test_*.py` its tail names.
   - The definitions are `_touched()` on both sides of the first parent against its own parent, kept where a graph file still defines them.
   - A case whose definitions were all deleted is dropped and counted on stderr. A diff that touched no definition keeps its empty set, as 324 does today.

   Test: `test_the_corpus_is_read_from_gate_records`, on a scratch repo history.
   - A round record with a FAIL attempt naming `tests/test_a.py` and then a PASS gives one case.
   - A PASS-only record, and a FAIL whose tail names no test file, give none.
   - With `subprocess.run` refusing any argv not led by `git`, the script still finishes.

   The test fails if a FAIL attempt behind a later PASS is missed, or if a non-git process runs.
10. R10. **The corpus is checked in and every case is tried.** The script's output for this repo is committed as `.sdlc/round-corpus.json`. `CORPUS` in `tests/test_round_tests.py` is read from that file, and the hand-drawn list is removed. `test_a_window_failure_is_picked` runs on each case. `test_the_known_misses_are_bounded` holds over the larger corpus: each known miss is a case, each has its reason, and together they are at most a fifth. The tests fail on a case the selector stops picking that isn't a known miss, and on a known miss it now picks.
11. R11. **The corpus reads a gate record as the factory does.** `test_the_corpus_reads_gate_records_as_the_factory_does` writes a record of three attempts (FAIL, FAIL, PASS) through the factory's own record shape. The corpus script's attempt split gives the same verdicts and tails as `factory.py`'s `read_gate_file()`. The test fails if the copy drifts from the factory's parsing.
12. R12. **A whole-checkout selection is parsed once per process.** Every result the selector derives from a file's text alone (`_parse`, `references`, `code_names`, `argv_strings`, `spans`), and each whole-root product built from those texts (`runners()`, `shared_assigned()`, `self_paths()`, `bound_modules()`, `commands()`, `reads_live_doc()`), is cached in-process. The key is the exact texts read, never a path, an mtime or a git call. Test: `test_a_second_selection_parses_nothing`. With `ast.parse` and `symtable.symtable` counted, a second `select_names(ROOT, {"queue_order"})` makes neither call, and returns the first call's list. It fails if a repeat call parses again.
13. R13. **The cache never serves a changed file.** Test: `test_the_cache_follows_an_edited_file`, on the scratch `repo`. Run `select_names`, then rewrite `tests/test_caller.py` with text of the same length that no longer names `caller`, all within the same second, and run it again. The pick changes. It fails if a stale graph or test reading is served.
14. R14. **The selector's docstring states the new rules.** `.sdlc/round-tests.py`'s module docstring says:
    - that a module docstring edit is prose;
    - that a shared file name matches by its path;
    - that parameters are read across modules and in rule (e);
    - that its parsing is cached on the text alone.

    Check: the `checks.md` section `## The selector states its narrowed rules`, which greps the docstring for `module docstring`, `shares`, `across modules` and `cached`.
15. R15. **The new script keeps the Windows rules.** `.sdlc/round-corpus.py` joins `tests/test_windows.py`'s list of scripts, so its subprocess calls are checked for `encoding="utf-8"`, with no `shell=True`, and its paths for `as_posix()`. `test_windows.py` fails if the script breaks one.

## Design

**D1, measure before changing a rule.** The build's first step happens before any selector edit. Replay the landed diffs of 352, 370, 371 and 372 through today's selector:
- Make a temporary worktree at each change's landed commit.
- Run this checkout's `.sdlc/round-tests.py` there with `SDLC_FORK=<commit>^` and `SDLC_CHANGED` set to the commit's paths.

Record in `notes.md` the count picked and which rule fired: loose, starters, a text needle, or reach.

- If 352's widener is R1's (a loose docstring line) and 370–372's are R1's or R4's, the design goes on as written.
- If a chain this spec doesn't name widens any of them, the build stops and escalates with the measurement. It does not invent a rule.

The same pass measures every cap (R3) before and after R5–R8, so the cost of the widening fixes is a number in the notes.

**R1, in `_touched()`.** When a number's owner is the module's first statement and that is an `ast.Expr` of a string constant, the line counts as `comment`, not `loose`. `changed_names()` also compares the module's own `_stripped()` on both sides. `_stripped()` is extended to remove a module docstring as it does a function's. If the module's code differs, any non-definition change stays loose, as now. `select()` already makes `reads_live_doc()` turn prose back into code, and R1 rides on the same switch.

**R4, in `select()`'s text loop.** One `git ls-files` (`select()` already runs git; `select_names()` does not) gives the names shared by two or more tracked paths. For a shared name, the bare-name needle is replaced by `_shared_name_read(text, path)`. That function walks the test's AST for:
- string constants equal to the parent folder name, or ending in `<parent>/<name>`;
- a `/`-join, `joinpath` or `Path(...)` whose last part is the name and whose base `_folders()` gives as holding `**`.

It returns True when the text won't parse. A base that `_folders()` gives as None (scratch) or as the checkout's root does not count.

**R5–R7, in `_arguments()` and `_scoped_calls()`.**
- `_arguments()` takes an optional `foreign` map: the helper modules' top-level `FunctionDef` parameter lists.
- In a test file's tree, a call to a name imported from a helper (`from factory_helpers import x`), or to `helper_module.x`, is recorded against `(module, x)`.
- `runners()` and `shared_assigned()` gain a third product: `helper_params`, the values each helper function's parameters receive across every test file. It is built once per root and cached (R12).
- `_starts()` takes the same `passed` map that `_scoped_calls()` builds, so a nested scope's parameters read as their callers' values (R6).
- R7 changes `expand()`. For any value, it walks the value's `ast.Name`s. Each name the caller assigns or receives as a parameter is resolved as now, and the result is returned with an env (`{name: values}`). `_scoped_calls()` merges that env into the callee's `given`, appending and never replacing.

All of this adds values only, so each change can only widen a pick.

**R8, `_joined(sides, sep, lost)`.** `lost` defaults to the current behaviour's side strings; `_strings()` passes `"--script"` and `_folders()` passes `"**"`. `reads_source()` returns True when a target's strings hold `"--script"`.

**R9–R11, the corpus.** `.sdlc/round-corpus.py` has its own `_git()`, with the same shape as the selector's:
- `git log --first-parent --format=%H%x00%s <base>` for the `Close` commits;
- `git ls-tree -r --name-only <commit>^1 -- .sdlc/work/<slug>/build work/<slug>/build` for the records;
- `git show` for each record's text;
- `git diff -U0` on `<commit>^1^..<commit>^1`, read by the selector's own `HUNK_RE` and `_touched()`.

The base is `git rev-parse --abbrev-ref origin/HEAD`, else `main`, the way `_resolve_trunk()` reads it. The attempt split copies `read_gate_file()`'s line rules: `## Attempt `, `Verdict: `, the `Last N lines` marker, and four-space tail lines. R11 pins the copy. A failing file is any `tests/test_[\w]+\.py` in a tail line. A file that `tests/` no longer holds is dropped and counted on stderr.

The JSON lives at `.sdlc/round-corpus.json`, so `kind()` reads a regeneration as `text`, which picks only the tests naming it. The script never writes it: the builder runs `uv run --quiet --script .sdlc/round-corpus.py > .sdlc/round-corpus.json`. `KNOWN_MISSES` stays in the test file, each entry with its reason.

**R12–R13, the cache.**
- `_parse`, `references`, `code_names`, `argv_strings` and `spans` are wrapped in `functools.lru_cache(maxsize=1024)` on their `text` argument.
- `_parse`'s callers never mutate a tree. `_stripped()` already deep-copies, and R12's test asserts that a second `select_names` returns an equal list.
- Whole-root products are keyed on `(resolved root, tuple of (relative path, text) for the files they read)`. Building the key reads the files but parses none of them.
- The cache is never keyed on a path or an mtime, so a scratch repo rewritten between calls gets a new key.
- `_tests(root)` and `_graph_files(root)` are read fresh on every call.

**Unchanged.** `CALLER_DEPTH` and `HUB_READERS` stay as they are: D1 measures, and from the code's reading, the walk isn't what widens. `round-check.sh`, `WIDEN`, `ALWAYS`, `main()` and `[commands] check` don't change.

## Contracts touched

- **`[commands] check` stays the landing's whole gate.** Every rule here changes only what `./round-check.sh` runs in a build round. The landing's tip gate, ship and CI still run `./check.sh` in full, so a narrower pick can let a round go green that the landing catches, never a landing.
- **`[review] sensitive` names `.sdlc/round-tests.py`.** The change gets the deep review. The selector still runs nothing but `git` (`test_select_names_runs_no_process` stays and covers the cache), and still prints `tests/` on any error.
- **Doubt still widens.** `WIDEN`, an unparsable file, an untracked script, a deleted definition and a live docstring read all keep their current rule. R1 narrows only a docstring whose module code is unchanged. R4 narrows only a name another tracked path shares. R5–R8 only widen.
- **The scripts run on Windows** (`tests/test_windows.py`). The new script uses `encoding="utf-8"` on every text `subprocess.run`, never `shell=True`, and shows paths with `as_posix()`. It writes no file, and R15 adds it to the list.
- **Nothing about a project.** The corpus names this repo's own changes and test files, as `CORPUS` does today, and no host's.
- **Gate records are read, never changed.** The `## Attempt <k>`, `Verdict:`, `Scope:` and tail shapes stay `factory.py`'s. The corpus script's copy of the parse is pinned by R11.
- **Script dependencies.** The new script's PEP 723 block declares none, so `pyproject.toml`'s `dev` group doesn't change.
- **This repo's process docs.** `.sdlc/SDLC.md`'s Stage 4 sentence ("the tests `.sdlc/round-tests.py` picks from the names the diff changed and their callers; any doubt runs every test") stays true and isn't edited.

No invariant needs to change.

## Alternatives rejected

- **Lowering `CALLER_DEPTH` or `HUB_READERS`, or not following readers through `agent`/`verdicts`.** From `command_parts()`, the walk ends at `evidence_problems` within two hops and never reaches a hub above it. Cutting the walk would drop real callers that 336's corpus and caps were set against, and it wouldn't fix what widened 352.
- **Narrowing rule (e) to the tests that start the one script owning a reached entry.** No test pins that `sdlc.py` never starts `factory.py`. Reading "a script starts another" from code (a process whose argv it can't read starts every script) cancels the narrowing, and a hand-kept map goes stale without a word. 348's `bound_modules()` already does what the intent's rule (e) outcome asks.
- **Drawing the corpus live from history on each test run.** CI's `actions/checkout` is a depth-1 clone, so a live draw would find no history there. Every landing with a new red attempt would also turn later branches red until someone looked.
- **Keying the cache on mtime and size, or on a hash of the tracked tree.** mtime can tie on a coarse filesystem when a same-size rewrite lands within a tick, which serves a stale graph. A tree hash needs `git`, and `select_names()` runs no process.
- **Matching a shared name when the test's words include the folder name `factory`.** 348's R1 dropped that word as a needle because it is far too wide: every `factory.py` mention matches. A string constant equal to the folder name is narrow and still catches `ROOT / "plugins" / "factory" / "README.md"`.
- **A staleness test for the checked-in corpus in the suite.** It would fail every branch cut after a landing that went red once. Refreshing the corpus is left to a person or a retrospective (see the questions).

## Verification

- `./check.sh` passes: ruff, format, the full suite (R1–R13, R15 in `tests/test_round_tests.py` and `tests/test_windows.py`) and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_round_tests.py --durations=15`: the whole-checkout tests (the caps, the corpus cases, the reference and docstring bounds) take well under their time before this change. Healthy is the corpus and cap tests together at a few seconds after the first, not 3–12 s each. Record before and after in `notes.md`.
- `uv run --quiet --script .sdlc/round-corpus.py | diff - .sdlc/round-corpus.json` prints nothing on the change's branch. The script's stderr shows the dropped-case counts.
- D1's replay, which a person can rerun. In a temporary worktree at each of 352, 370, 371 and 372's landed commits, run `SDLC_FORK=<commit>^ SDLC_CHANGED="$(git diff --name-only <commit>^ <commit>)" uv run --quiet --script <path-to-clone>/.sdlc/round-tests.py | wc -l`. Healthy is 352's evidence-only diff picking about a fifth of the suite, not the whole.
- The person's own check after it lands: the next factory changes' `build/round-*.gate.md` attempts with `Scope: round` show `Seconds:` well below their land gate's. This needs real rounds, so it isn't a requirement's check.
- `checks.md`'s section for R14, run by `accept`.

Boundaries:
- **Always:** widen on doubt; run only `git`; read gate records as written.
- **Ask first (escalate):** if D1 finds a widener this spec doesn't name; if any of R3's caps would have to rise; if the corpus's known misses pass a fifth.
- **Never:** touch `round-check.sh`, `[commands] check`, the gate record's shape, `CALLER_DEPTH` or `HUB_READERS`; add the corpus to `check.sh` as a staleness gate.

