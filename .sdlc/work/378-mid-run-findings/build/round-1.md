## Builder report: round 1, 378-mid-run-findings

All 19 requirements are built and tested, and nothing changed in the code since my first reply. The 15 test files this change touches pass (2,452 passed, 54 skipped), ruff is clean and strict plugin validation passes. Both `checks.md` checks pass. Nothing is committed and `HEAD` hasn't moved. I reran the one cited command the script couldn't match, unpiped; it passes.

**Slices built, each test first** (plan.md says which test proves which requirement):

1. **The person's write mid-session (R1–R4).** The new `factory.py tell <NNN> --to direction` reads `runs/tell.md` and appends `- [x] R<n> (person, direction): …` to the ledger.
   - Before writing, it records a person's-write row in the records ledger: `{"change", "record", "from", "sha256"}`. No reader treats that row as vouching for a record.
   - `session_edits()` now asks `person_chain()` whether the ledger got from the session's starting text to the text now through those rows alone. If so, the change is the person's; an agent's edit before or after a `tell` breaks the chain and still stops the run.
   - Every `claude` session gets `SDLC_FACTORY_AGENT_SESSION`. `child_env()` strips it from host commands, `command-run` gives it back to the agent's own commands, and `tell` refuses while it is set.
   - I saw R1 and R4 red before the code. For R3 I switched the chain check off: the two told-mid-session tests failed, and both agent-edit tests stopped either way.
2. **R5.** A direction told during a builder session, and one told while reviews are in flight, both read as `direct`, never `stop`. The test was red before slice 1, since `tell` didn't exist.
3. **Findings (R6–R8, R10).**
   - `- FINDING:` lines are read the way decisions are: continued, indented or backticked. Continuation stops at the next raised line, so a later finding isn't folded into an earlier one.
   - They are filed once by their text as `(…, finding)`, a fourth ledger kind.
   - `verdicts` lists open ones in `findings` at every step, and they stop nothing.
   - `tell --to D<n>` ticks an open finding. `ask` lists findings and reads an answered one like a look, so it never asks for a rebuild. Autopilot refuses to answer one.
   - Red first, except `test_an_open_finding_stops_nothing`, which guards against a regression and passed from the start.
4. **Board and status (R7, R9).** `factory_records` keeps findings out of pending, assumed, the ledger-line count and ship's list, and gives a `findings` field. `needs_of()` adds `read finding D<n>` at `build` and `test`, and `decide_step()` points at `/sdlc-factory:decide` for it. Red first.
5. **The amendment (R11, R12).** An answer starting `add a requirement:` makes `verdicts` name the new `amend` step, after `move` and before `upgrade`. `factory.py amend` adds one `R<k>. <words> (added by D<n>)` line to `## Requirements`. `amend` is also in `PAUSES` and in its copy in `factory_records.py`. These 13 tests and the code went in one call, so I never saw them red; they couldn't have passed before, since `cmd_amend` and `amend_answers` didn't exist.
6. **Autopilot (R14).** `hold_causes()` holds on an open finding and on an `add a requirement:` answer autopilot gave itself; its step loop also holds on `amend`. Red first.
7. **Prompts, skills and maps (R13, R15, R16).**
   - The direction prompt part and `builder.md` offer `add a requirement:` for added scope, and the builder and all seven reviewers say when to write `- FINDING:`.
   - The build skill now writes directions only through `tell`, reports each finding once, answers findings with `tell --to <D>` and has an `amend` step. Both new commands have their `Bash(...)` rules. The decide skill asks findings like looks.
   - The README's step table, `FEATURES.md` and `PROCESS.md` include the new commands.
   - I edited the agent files before writing their test, which breaks test-first order.
8. **Docs and nits (R17–R19).** I described directions, findings, the amendment and autopilot's holds in the factory README and REFERENCE, and named `amend` and `tell` in AGENTS.md. R17 and R18 are proved by `checks.md`. The R18 clause is cut in REFERENCE, the factory README and `command_slots()`'s docstring, as the nit asks. R19's test is a regression guard and passed from the start.

**Where I departed from the spec or the plan (plan.md updated for each):**
- R4's `child_env` test is in `tests/test_autopilot.py`, next to the existing `child_env` tests. The spec names `tests/test_factory.py`, which doesn't exist.
- The old 273 R10 test now checks for the line `tell` writes, because R15 stops the build skill editing the ledger itself.
- I re-recorded `tests/prompts/direct.txt` for the new direction text.

**Left in notes.md:**
- **A builder can still delete a direction unseen.** If it removes one `tell` wrote mid-session and restores the ledger exactly as its session started, the guard sees no change. This is a follow-up.
- **Two `test_machine.py` tests fail in my own session's full run.** They fail whenever `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the environment, and pass with both unset (cited below), so they will fail the same way under any agent session. The full run I did through `factory.py check` failed 7 tests; the other 5 were mine and are fixed (encoding and newline in portable tests, an AGENTS.md line over 100 columns). I didn't rerun the whole suite after those fixes.

- DECISION: [default] Should `amend` put the new requirement after the last item's sub-bullets, not at `requirement_items()`'s last `end` as R12 says? Going ahead with after the sub-bullets.
  - OPTION: after the sub-bullets — a last requirement with sub-bullets (as R3 has) keeps them; the edit lands a few lines below the spec's wording
  - OPTION: at the last `end`, as worded — matches R12 exactly; the new item splits the last requirement from its own sub-bullets
  - WHY: R12 says "right after the last item", and an item's sub-bullets are part of it; `test_amend_adds_one_numbered_requirement_and_nothing_else` covers the sub-bullet case
- DECISION: [default] Put R4's `child_env` test in `tests/test_autopilot.py`, not the `tests/test_factory.py` the spec names? Going ahead with test_autopilot.py.
  - OPTION: tests/test_autopilot.py — sits beside the two `child_env` tests already there; departs from the file the spec names
  - OPTION: a new tests/test_factory.py — matches the spec; a one-test file that splits the `child_env` tests across two files
  - WHY: the spec names a file that doesn't exist, and the existing `child_env` tests live in test_autopilot.py

- UNTESTABLE: none
- PERSON: run a real `/sdlc-factory:build` of a small Tier 2 change with a direction given while a review round runs, and check there is no stop and no `runs/edited.md` (a paid run), the maintainer
- PERSON: have a builder or reviewer write a `- FINDING:` line, and check the supervisor reports it, the card moves to Needs you, and `tell --to D<n>` clears it (a paid run), the maintainer
- PERSON: answer `add a requirement: …` in a live run, and check `amend` adds one numbered line and the next review names it (a paid run), the maintainer

## Evidence

$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_factory_agent.py tests/test_autopilot.py tests/test_board.py tests/test_sdlc.py tests/test_factory_docs.py tests/test_skills.py tests/test_feature_map.py tests/test_factory_park.py tests/test_prompts.py tests/test_modules.py tests/test_windows.py tests/test_records_ledger.py
$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && claude plugin validate --strict .
$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && python3 -c "import re,subprocess,sys; s=open('.sdlc/work/378-mid-run-findings/checks.md').read(); rs=[subprocess.run(['sh','-c',b]).returncode for b in re.findall(r'\`\`\`sh\n(.*?)\`\`\`', s, re.S)]; print(rs); sys.exit(any(rs) or len(rs) != 2)"
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -p no:xdist "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait"
