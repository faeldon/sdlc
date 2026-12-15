---
id: 392
slug: guard-command-position
kind: spec
created: 2026-12-15
updated: 2026-12-15
---

# 392 — The user-only guard refuses only a step it would run, not one a command mentions · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Each test below is in `tests/test_guard.py`, which is `portable` at module level, so CI's Windows job runs it too. "Outside its skill" means a transcript whose active skill is `sdlc:status`. "Inside" means one whose active skill grants the step.

1. **A mention passes.** A Bash command that only mentions a guarded step passes with nothing printed, and it loads neither `metrics.py` nor the skills. The test is `test_a_mention_passes`. It is parametrized, and it monkeypatches `guard._metrics` and `guard.guarded` to raise. It fails if any case is denied, asked about, or reads either one. The cases:
   - `issue-391-heredoc`: #391's own shape, `cat > issue.md <<'EOF'` followed by prose that quotes `sdlc.py retro`, a `don't` among it, then `EOF`.
   - A quoted heredoc fed to `tee` and to `gh issue create --body-file -`.
   - An unquoted heredoc to `cat` whose body mentions `sdlc.py new x` with no `$(…)` or backtick.
   - `git commit -m "… sdlc.py close 012 …"`.
   - `gh issue create --title "…" --body "… sdlc.py ship …"`.
   - `grep -rn 'sdlc.py inbox-commit' scripts/`.
   - `echo "then sdlc.py new x" >> notes.md`.
   - A `$'…'` string.
   - A comment, `ls # sdlc.py new x`.
2. **A run is still refused wherever it runs.** A Bash command that runs a guarded step is denied outside its skill and passes inside it. The test is `test_a_run_is_denied_wherever_it_runs`, parametrized as `test_every_way_the_command_is_written` is. It fails if any case passes outside or is refused inside. The cases:
   - The plain form.
   - After `&&`, `||`, `;`, `|`, `|&`, `&` and a newline.
   - Inside `( … )` and `{ …; }`.
   - In `$(…)`, in backticks, and in `<(…)`.
   - In `$(…)` inside a double-quoted argument: `git commit -m "$(uv run … sdlc.py new x)"`.
   - In `$(…)` or backticks in an unquoted heredoc's body fed to `cat`.
   - In a heredoc fed to a shell, quoted or not: `bash <<'EOF'`, `sh <<EOF`.
   - In a here-string, `bash <<< "…"`.
   - Through `sh -c "…"`, `bash -lc '…'`, `zsh -c` and `eval "…"`.
   - Behind `env FOO=1`, `X=1`, `sudo`, `nohup`, `time` and `command`.
   - With a backslash-newline between the script's path and its step.
   - With the step word quoted, `sdlc.py "new"`.
3. **Every way a skill writes a step is still found.** For every bash command in every `sdlc` skill's `SKILL.md` (`sdlc.bash_commands()`), `run_steps()` finds every guarded step that `subcommands()` finds in it. The test is `test_every_skill_command_is_still_found`, which fails on the first command where a step goes missing.
4. **A line the guard can't parse refuses the plain run form and nothing else.** When the scanner can't parse a command (an unterminated quote, `$(` or backtick), the guard falls back to `RUN_RE` and refuses a run in a command position. A mention in the rest is let through. The test is `test_an_unparsed_line_refuses_only_the_run_form`. It fails unless both of these hold:
   - `uv run --quiet --script … sdlc.py new x; echo "oops` is denied.
   - `git commit -m "about sdlc.py new x` (unterminated) prints nothing.
5. **PowerShell keeps today's text match.** A `PowerShell` call is judged by `subcommands()` over its whole text, as today. So is a `pwsh` or `powershell` program's argument inside a Bash command. `test_powershell_is_guarded_too` is extended so that a run is denied and a mention in a here-string (`@' … sdlc.py new x … '@`) is still denied. That pins the boundary, so loosening it is a deliberate change.
6. **`guarded()` reads the skills' rules as it does today.** It still applies `subcommands()` to each rule's text. The existing `test_guarded_is_the_skills_rules_less_read_only` passes unchanged and fails if a step drops out.
7. **The cheap exit stays first.** A command whose text holds no non-read-only `sdlc.py` step returns before the scanner runs. `test_a_call_with_no_sdlc_reads_no_skill` is extended to monkeypatch `guard.run_steps` to raise, and to check that both `git status` and `_run('status') && _run('vet')` print nothing.
8. **The scanner never raises and never says `allow`.** `run_steps()` returns a list on any of these inputs:
   - An unbalanced `$(`.
   - A trailing lone backslash.
   - A `<<` with no delimiter.
   - An unterminated heredoc, whose body runs to the end as bash reads it.
   - 50 levels of nested `$(…)`. Past `DEPTH` the innermost text gets `subcommands()`, so a run there is still denied.
   - A 200 KB heredoc.

   The test is `test_the_scanner_never_raises`. `_decide()` in the test file asserts that no decision is ever `allow`. The existing `test_guard_reads_through_metrics_and_imports_nothing_else`, `test_no_command_prints_nothing` and `test_the_script_runs_on_its_own` still pass: stdlib only, no subprocess, no `sdlc.py`, exit 0.
9. **The docs say where a step is matched.** Two docs change:
   - `docs/REFERENCE.md`, *The user-only guard*, says a step is matched where the call would run it, and that text the call only writes is not a run: a quoted heredoc, a quoted argument, a comment. It also says a PowerShell call is matched on its text.
   - `scripts/guard.py`'s docstring says the same, and that a literal `eval` or `sh -c` string is followed while a built one still gets past.

   Check: the `checks.md` section `## The docs say where a step is matched`.

## Design

**Assumptions checked in the code.**
- `guard.py` is a standalone stdlib script, loaded by path in the tests (`_load`). It loads `metrics.py` only after it has found a guarded step (`decide()`, `test_an_unguarded_call_reads_nothing`).
- `subcommands()` serves two readers: `decide()` over a command, and `guarded()` over a `Bash(...)` rule's text.
- Every skill rule runs `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py <step> *`.
- `retro`, `inbox-commit`, `new`, `close` and `ship` are all guarded.
- Claude Code's Bash tool is a POSIX shell on every platform, Git Bash on Windows included.

**Two readers, kept apart.** `subcommands()` and `STEP_RE` stay exactly as they are. They are the text match `guarded()` uses on rules, the cheap first filter, and the whole judgment for PowerShell. A new function, `run_steps(command) -> list[str]`, returns the steps a POSIX command would run, in order. `decide()` becomes:
1. Not a shell tool, or no command: return None (unchanged).
2. `steps` = the non-read-only `subcommands(command)`. If there are none, return None. This is the first and fastest exit, unchanged (R7).
3. Only for `Bash`: `steps` = the non-read-only `run_steps(command)`. If there are none, return None, before `guarded()` or `metrics.py` is touched (R1).
4. The rest is unchanged: `guarded()`, the transcript, `deny` or `ask`, with the same wording.

**The scanner (`_scan(text, depth)`).** It is a single pass over the characters, written by hand with `re` only. It yields simple commands as word lists and collects the nested texts that bash would run, each scanned again at `depth + 1`.
- **Words and separators.** Unquoted whitespace splits words. These end a simple command: newline, `;`, `&`, `&&`, `|`, `||`, `|&`, `(` and `)`. `{` and `}` and reserved words are just words.
- **Redirections.** `>`, `>>`, `<`, `>&`, `<&`, `&>`, `&>>` and an fd-prefixed form are dropped with their target word, so they never split a pair and are never read as a separator.
- **Quoting.** `'…'` is literal. `$'…'` is literal with `\'`. `"…"` keeps its text and scans the `$(…)` and backticks inside it as commands. An unquoted `\x` is `x`, and backslash-newline is removed.
- **Comments.** An unquoted `#` at the start of a word comments out the rest of the line.
- **Substitutions.** `$(…)`, `$((…))`, backticks, `<(…)` and `>(…)` are captured to their balanced end, respecting the quotes inside, and scanned as commands.
- **Heredocs.** `<<WORD`, `<<-WORD` and a quoted delimiter (any quote in it) are registered on the current simple command. The body is read from the next newline to the line equal to `WORD` (leading tabs stripped for `<<-`), or to the end of the text if that line never comes, as bash does. An unquoted body gets only its `$(…)` and backticks scanned, since that is the expansion bash does. A quoted body is data. `<<<` takes the next word as the body.
- **Shells.** Find the program: the first word after `VAR=…` assignments and the `WRAPPERS` (`env` with its options and assignments, `command`, `exec`, `nohup`, `time`, `nice`, `sudo` with its options, `timeout` with its options and duration, `builtin`). Its basename, without `.exe`, is compared with `SHELLS` (`sh`, `bash`, `zsh`, `dash`, `ksh`, `mksh`, `fish`). If it is one of them:
  - the word after `-c`, or after an option cluster holding `c` (`-lc`, `-ec`), is scanned as commands;
  - its heredoc and here-string bodies are scanned as commands, quoted or not.

  If the program is `eval`, its remaining words, joined with spaces, are scanned as commands. If the program is `pwsh` or `powershell`, its words get `subcommands()` (R5). Any other program's stdin and arguments are data.
- **A step.** In each simple command, a step is run where a word ends in `sdlc.py` and the next word fully matches `[a-z][a-z-]*`. A quoted sentence is one word, so it never pairs. Unquoted words that happen to read `sdlc.py new` as two arguments (`echo sdlc.py new`) still pair and are refused, as today. That cost is accepted, because a pair is never mistaken for a mention when it is a run.
- **Depth and failure.** Past `DEPTH = 8` nested texts, the innermost text gets `subcommands()` (refuse on any mention). An unterminated quote, `$(` or backtick raises an internal `_Unparsed`. `run_steps()` catches it and returns `RUN_RE.findall(command)` (R4). `RUN_RE` matches the run form only in a command position: at a line start, or after `;`, `&`, `|`, `(`, `$(` or a backtick, past any `VAR=x ` assignments. The forms are `uv run … --script <path>sdlc.py <step>`, `python…`/`py <path>sdlc.py <step>`, or `<path>sdlc.py <step>`, with no separator between program and step. Any other exception inside `run_steps()` falls back to `subcommands()`, so a scanner bug refuses, never lets through.

**Cost.** The scanner runs only when the text already names a non-read-only step, and it is linear in the command's length, nesting included. It adds no import (`re` is already loaded).

**Edge cases the requirements name.**
- #391's heredoc is quoted, so its body is data.
- An apostrophe in a quoted heredoc's prose is never read as a quote, because the body is consumed line by line before quoting applies.
- A backtick in markdown inside an unquoted heredoc is a real command substitution, and bash would run it. So it is refused, correctly.

**Boundaries.**
- *Always:* refuse a step the call would run outside its skill. Refuse the run form when a line won't parse. Judge PowerShell by its text.
- *Ask first:* nothing new. `ask` still fires only when the transcript or the skills can't be read.
- *Never:* `allow`, a subprocess, a write, an import beyond the stdlib, a change to the refusal's wording, `guarded()`'s reading or `READ_ONLY`, or following PowerShell's quoting.

## Contracts touched

- **The user-only guard (AGENTS.md, *The user-only guard*; 377).** The guard denies a granted step unless the person's newest skill grants it, asks when it can't tell, and never says `allow`.
  - Stays inside: the decision after a step is found is untouched. Only *finding* a step is narrowed, to the steps a shell would run.
  - The bar stays "a helpful model, not an adversarial one". A built string in `eval`, an alias, or a shell outside `SHELLS` still gets past, as the docstring already says of `eval`.
- **No dependencies, no `sdlc.py`, no subprocess, exit 0** (`test_guard_reads_through_metrics_and_imports_nothing_else`, `test_the_script_runs_on_its_own`). The scanner is `re` and plain Python in `guard.py`. It does not copy any of `metrics.py`'s readers (the test forbids it), and it loads `metrics.py` no earlier than today.
- **`guarded()` read from the skills, never a list kept by hand.** It is unchanged (R6). `SHELLS` and `WRAPPERS` are lists of shell programs, not of steps, so no step list is kept by hand.
- **`READ_ONLY` is a pinned copy.** It is unchanged.
- **The scripts run on Windows.** No platform module, no `subprocess`, no file write. The new tests stay `portable`.
- **Nothing local.** Test data uses neutral examples (`reopen-drafts`, `x`, `012`). #391 is this repo's own issue.
- **The factory never meets the guard.** Unchanged: no factory skill or agent is touched.
- **A doc's claim the change made false** (REVIEW.md). Two docs describe what the guard matches: REFERENCE.md's paragraph and `guard.py`'s docstring. Both are updated (R9). AGENTS.md's sentence ("denies an `sdlc.py` step a skill grants") and FEATURES.md's line stay true, so they are left as they are.
- **A reader of what an agent writes, built for one shape** (REVIEW.md). The guard reads commands a model writes. R1, R2 and R3 test it on many real shapes, the skills' own commands included, and the failure direction is a refusal, never a pass.

No invariant needs to change.

## Alternatives rejected

- **`shlex` (POSIX), then judge each word.** It has no idea of heredocs, `$(…)`, backticks or `<(…)`. With `punctuation_chars` it splits operators but still treats `"$(…)"` as one inert word, so a run inside a commit message's substitution would pass. On #391's own heredoc it raises at the first apostrophe. `metrics.py`'s `_segments()` is shlex with a `.split()` fallback, so it has the same blind spots, and reaching it would load `metrics.py` on every mention.
- **Blank the quoted text with a regex (`QUOTED_RE`, as `metrics._shell` does), then run `STEP_RE`.** It is close to this design and smaller, but it can't balance a `$(…)` that holds quotes, it misreads an apostrophe in heredoc prose as an open quote, and it would blank `sh -c "…"`, which is exactly what must be read.
- **A list of data programs (`cat`, `tee`, `gh`, `git`, `echo`, `grep` …), with anything else's arguments read as commands.** It misses fewer runs fed to unknown programs, but it keeps refusing every unlisted program that writes text (`python -c "print(…)"`, `jq`, `printf`). The list would also grow with every false refusal. The shells a model actually feeds commands to are few and fixed. This is left open below as the person's call.
- **Follow PowerShell's quoting too.** That would be a second scanner (here-strings `@'…'@`, the backtick as escape, the `&` call operator, `-Command`), more surface than the false positive it fixes. PowerShell keeps today's behaviour: every mention refused, nothing missed.
- **Reword the refusal to say which words matched.** Once a refusal fires only on a run, the misleading "start /sdlc:retro" stops appearing for a mention. A hint about writing text through a file tool would also teach a way round. Left open below.
- **Allow everything the scanner can't parse.** Rejected by the intent: the plain run form stays refused (R4).

## Verification

- `uv run --group dev pytest tests/test_guard.py -q`: every test passes, the new R1–R8 cases included, and no `Traceback` in the output.
- `uv run --group dev pytest -q -m portable`: passes, as CI's Windows job runs it.
- `./check.sh`: ruff, the formatter, the whole suite and `claude plugin validate --strict` are all green.
- `uv run --quiet --script scripts/sdlc.py accept <id>` runs the `checks.md` section for R9.
- **The person's, in a session with the plugin read in place (`claude plugin list` shows `Read from:`), no skill started:**
  - Ask for an issue body about `sdlc.py retro` written with `cat > /tmp/b.md <<'EOF'`: it runs, and nothing is refused.
  - Ask the model to run `sdlc.py inbox-commit` by hand: it is denied, naming `/sdlc:bug`, `/sdlc:idea` and `/sdlc:triage`.
  - In a `/sdlc:intent` session, `new` still runs behind its WAIT.

