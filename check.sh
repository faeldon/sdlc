#!/usr/bin/env bash
# Everything that says whether this plugin is correct. Fail-fast: a step that fails stops the rest,
# so a green finish means every step ran and passed.
set -euo pipefail
cd "$(dirname "$0")"

# `--round` is a factory build round's gate, this repo's `[commands] round_check` (445): the same
# steps, with pytest told `--round`, which leaves out the slow scratch-repo tests
# `tests/round_gate.py` names unless the round's changed paths (`SDLC_CHANGED`) hold one of their
# triggers. Run plainly, as CI, the landing and ship run it, nothing is left out. Any other
# argument is refused before a step runs.
round=()
case "$#:${1-}" in
  0:) ;;
  1:--round) round=(--round) ;;
  *) echo "usage: ./check.sh [--round]" >&2; exit 2 ;;
esac

# `SDLC_SCRATCH`, this repo's own and optional, names a folder for the suite's temp files (466):
# `TMPDIR` points there, so pytest's numbered `pytest-of-<user>/pytest-N` folders, one a run, go
# under it rather than the system's temp folder (docs/CONTRIBUTING.md, *A scratch folder for the
# suite*). Unset or empty, nothing changes. Set but not a folder that can be written, it is
# refused before a step runs, never run somewhere else unseen.
if [ -n "${SDLC_SCRATCH:-}" ]; then
  if [ ! -d "$SDLC_SCRATCH" ] || [ ! -w "$SDLC_SCRATCH" ]; then
    echo "SDLC_SCRATCH is not a folder that can be written: $SDLC_SCRATCH" >&2
    exit 2
  fi
  export TMPDIR="$SDLC_SCRATCH"
fi

uv run --quiet --group dev ruff check .
uv run --quiet --group dev ruff format --check .
# No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
# tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
# the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
# worker that runs out takes queued tests from a busy one. The summary's `skipped` count is
# expected: the pairs of board states that can't overlap, and the `browser` tests on a machine
# without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
# The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
# optional factory is a plugin of its own.
claude plugin validate --strict .
claude plugin validate --strict plugins/factory
