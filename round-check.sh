#!/usr/bin/env bash
# A factory build round's gate: what `check.sh` checks, narrowed to what the round's diff can
# affect. `[commands] round_check` names it, and `factory.py gate` hands it the round's changed
# paths in `SDLC_CHANGED` (one a line) and its merge base in `SDLC_FORK`. Without them, as when a
# person runs it, it is `check.sh`. Fail-fast: a step that fails stops the rest.
set -euo pipefail
cd "$(dirname "$0")"

if [[ -z "${SDLC_CHANGED+set}" || -z "${SDLC_FORK:-}" ]]; then
  exec ./check.sh
fi

# Ruff and the formatter on the changed Python files that still exist; none, and neither runs.
py=()
while IFS= read -r path; do
  if [[ "$path" == *.py && -f "$path" ]]; then
    py+=("$path")
  fi
done <<< "$SDLC_CHANGED"
if (( ${#py[@]} )); then
  uv run --quiet --group dev ruff check --force-exclude "${py[@]}"
  uv run --quiet --group dev ruff format --check --force-exclude "${py[@]}"
fi

# The tests `.sdlc/round-tests.py` picks for the changed paths, the always-run set among them, or
# `tests/` for all, with `worksteal` as in `check.sh`. No tolerance for pytest's exit 5 either.
picked=$(uv run --quiet --script .sdlc/round-tests.py)
tests=()
while IFS= read -r path; do
  if [[ -n "$path" ]]; then
    tests+=("$path")
  fi
done <<< "$picked"
uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal "${tests[@]}"

claude plugin validate --strict .
claude plugin validate --strict plugins/factory
