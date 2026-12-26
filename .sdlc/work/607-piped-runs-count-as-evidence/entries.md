# 607-piped-runs-count-as-evidence — entries

## [2026-12-26-38] [nit] command-run stops a call whose eval word shlex can't split
cmd_command_run() calls tool_command() for every Bash call told a stage file, which raises ValueError on an eval word shlex can't close (an ANSI-C $'…' quote), so the agent's command never runs; call it only once a capture would follow.
Theme: evidence
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 607-piped-runs-count-as-evidence (correctness)

## [2026-12-26-39] [nit] A run that wrote no stage line can take another run's line
staged_calls() hands out readable lines in order, so a run errexit stopped before its capture, or one that left only its key, can take the next run's line, or a sub-agent's, when the exits agree, and a whole-pipe citation of the later run passes on a red producer.
Theme: evidence
Paths: plugins/factory/scripts/evidence.py
Cost: M
Value: low
Raised by: 607-piped-runs-count-as-evidence (correctness)

## [2026-12-26-40] [nit] A hook-refused call still costs its rerun the stage line
staged_calls() leaves only _refused() calls out of `want`; a call a PreToolUse hook refused never reached command-run either, so leave _hook_refused() calls out too.
Theme: evidence
Paths: plugins/factory/scripts/evidence.py
Cost: S
Value: low
Raised by: 607-piped-runs-count-as-evidence (correctness)

## [2026-12-26-41] [nit] READING_RE misses set -e -v and shopt -o verbose
READING_RE reads only the first option word after `set`, so `set -e -v`, `set -x -v`, `set -euo pipefail -o verbose` and `shopt -o -s verbose` still get a capture bash echoes to stderr.
Theme: evidence
Paths: plugins/factory/scripts/evidence.py
Cost: S
Value: low
Raised by: 607-piped-runs-count-as-evidence (correctness)

## [2026-12-26-42] [bug] An untold piped run can let a red producer pass
Found by the review of 607-piped-runs-count-as-evidence. _expected_run() lets an earlier told green outrank a later untold `pytest -q 2>&1 | tail -5`, and a cited pipe before `&&` is judged by its last stage.
Severity: med
Paths: plugins/factory/scripts/evidence.py
