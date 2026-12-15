The guard now refuses an `sdlc.py` step only where a Bash call would run it, so #391's heredoc and other text that only mentions a step pass with nothing printed. A real run is still refused outside its skill. The work is uncommitted for your review at the landing. The guard tests pass (114), the R9 acceptance check passes, and the neighbouring test files pass (1,114). I didn't run the full gate.

The installed guard refused one of my own commands during the build: a heredoc writing a probe script that mentioned `sdlc.py new` and `sdlc.py ship` ("`sdlc.py new` is a step of /sdlc:intent; `sdlc.py ship` is a step of /sdlc:ship…"). That is #391's bug. I wrote the script with the file tool instead, so the refused command isn't cited below.

## Slices built
1. **Mentions pass (R1, R7).** `run_steps()` and a hand-written scanner in `scripts/guard.py`. It reads words, quotes (`'…'`, `"…"`, `$'…'`), backslashes, comments, separators, redirections and heredocs. A quoted heredoc body is treated as data. `decide()` runs the scanner only for Bash, after the cheap first filter and before `guarded()` or `metrics.py` is loaded.
2. **A run is still found (R2).** `$(…)`, backticks and `<(…)` are scanned as commands, including inside double quotes and unquoted heredoc bodies. So are a shell's `-c` string and its heredoc or here-string bodies, and an `eval`'s words. Wrappers (`env`, `sudo`, `nohup`, `time`, `command`, …) and `X=1` assignments are skipped to find the program.
3. **Lines that won't parse, and robustness (R4, R8).** An unterminated quote, `$(` or backtick falls back to `RUN_RE`, which only matches the plain run form where a command starts. Any other error falls back to `subcommands()`, so a fault refuses rather than lets through. Past `DEPTH` (8) levels of nesting, the innermost text is matched as text.
4. **PowerShell (R5).** A `pwsh`/`powershell` program inside a Bash command, and any PowerShell call, keep today's text match.
5. **Docs (R9).** REFERENCE.md and `guard.py`'s docstring now say where a step is matched. A new `checks.md` holds R9's acceptance check.

## Tests added (`tests/test_guard.py`)
- `test_a_mention_passes`: R1, 11 cases, including `issue-391-heredoc` and Claude Code's own `git commit -m "$(cat <<'EOF' …)"` form. `_metrics` and `guarded` are patched to raise, which proves neither is read.
- `test_a_run_is_denied_wherever_it_runs`: R2, 36 cases. Each is denied under `sdlc:status` and passes under `sdlc:intent`. Before the fix it failed for the missing `run_steps`, and the `backslash-newline` and `quoted-step` cases failed because the old text match misses them.
- `test_every_skill_command_is_still_found`: R3. All 83 skill commands that name `sdlc.py` parse without falling back.
- `test_an_unparsed_line_refuses_only_the_run_form`: R4.
- `test_powershell_is_guarded_too`, extended: R5. A run, a mention in a here-string, and `pwsh -Command` inside Bash are all denied.
- `test_a_call_with_no_sdlc_reads_no_skill`, extended: R7.
- `test_the_scanner_never_raises` (8 inputs) and `test_a_run_past_depth_is_still_found`: R8. `_decide()` now also asserts the guard never returns `allow`.
- R6: `test_guarded_is_the_skills_rules_less_read_only` passes unchanged.

## What changed in `plan.md`
I wrote it from scratch and recorded two departures from the spec's design. Each is also a default below.

## Left in `notes.md`
- Shells the scanner doesn't follow still get past: `xargs sh -c`, `find -exec sh -c`, `python -c os.system`.
- A `bash <<'EOF'` body containing a lone apostrophe can't be scanned, so that call falls back to `RUN_RE`.

- DECISION: [default] For Bash, filter first with `NAMED_RE` (today's `STEP_RE`, plus a backslash-newline or a quote before the step) instead of `subcommands()`. Going ahead unless told otherwise.
  - OPTION: `NAMED_RE` for Bash — R2's `backslash-newline` and `quoted-step` runs are refused; `STEP_RE` itself is unchanged for `guarded()` and PowerShell
  - OPTION: `subcommands()` as the spec's design says — matches the design word for word; those two R2 cases pass unrefused
  - WHY: R2 lists both cases, and the old filter never names them, so the scanner would never see them.
- DECISION: [default] Match a shell reading a pipe (`echo "…" | bash`, `… |& sh -s`) on its text, as before, instead of treating the piped text as data. Going ahead unless told otherwise.
  - OPTION: text match for a piped shell — `echo "<run>" | bash` stays refused, as it is now; a mention piped into a shell is refused too
  - OPTION: treat it as data, as the design's "any other program's arguments are data" reads — one rule; a string piped to a shell becomes a new way past the guard
  - WHY: the intent says a string fed to a shell must stay refused where it is refused now.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_guard.py
$ uv run --group dev ruff check scripts/guard.py tests/test_guard.py && uv run --group dev ruff format --check scripts/guard.py tests/test_guard.py
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_defaults.py tests/test_surface.py
$ sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/392-guard-command-position/checks.md)"
$ uv run --group dev python -I /tmp/probe392/probe.py "$PWD"
