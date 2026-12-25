#!/usr/bin/env bash
# Everything that says whether this plugin is correct. Fail-fast: a step that fails stops the rest,
# so a green finish means every step ran and passed.
set -euo pipefail
cd "$(dirname "$0")"

# `--round` is a factory build round's gate (445), which this repo's `[commands] round_check`
# runs here or, with `--remote` below, on GitHub Actions: the same
# steps, with pytest told `--round`, which leaves out the slow scratch-repo tests
# `tests/round_gate.py` names unless the round's changed paths (`SDLC_CHANGED`) hold one of their
# triggers. `--rest` (484) is pytest alone, told `--rest`, which runs exactly what `--round` left
# out for the same `SDLC_CHANGED`: a landing's `[commands] land_rest`, which this repo no longer
# sets (565), so it runs by hand. `--failed` is this repo's `[commands] bisect_check` (564): a
# bisected prefix of a landing train whose tip's gate was red, told that gate's record
# (`SDLC_RED_GATE`, attempt `SDLC_RED_ATTEMPT`). When `tests/failed_gate.py` can name the test ids
# that failed there, pytest alone runs, told `--failed`, which keeps only those ids; when it can't
# (a failure outside pytest, an error, fewer ids than pytest's count, no record), every step runs,
# as a plain run. Its pass settles only the bisect: the train's tip is always gated by `check`.
# Run plainly, as CI, ship and every landing run it, nothing is left out.
# `--round --remote` is the round gate run on GitHub Actions on the private gate mirror (565),
# this repo's `[commands] round_remote` (567): `tests/remote_gate.py run` runs the lint, the
# format check and `pytest --round` there; its 0 leaves only the validates to run here, and any
# other exit is this one's, run nothing after it: 75 (the remote couldn't run) hands the round
# gate back, which the factory then runs here as `round_check`, `--round` alone, on a gate's
# share, and a person runs as `./check.sh --round`. Any other argument is refused before a step
# runs.
round=()
rest=false
failed=false
remote=false
case "$#:${1-}:${2-}" in
  0::) ;;
  1:--round:) round=(--round) ;;
  1:--rest:) rest=true ;;
  1:--failed:) failed=true ;;
  2:--round:--remote) round=(--round); remote=true ;;
  *) echo "usage: ./check.sh [--round [--remote] | --rest | --failed]" >&2; exit 2 ;;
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

if [ "$rest" = true ]; then
  # Exit 5 (nothing to run) is a pass only when the round left nothing out: `conftest.py` says so.
  exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --rest
fi

# The reader says on one line which runs and why; exit 0 names ids, anything else runs every step.
if [ "$failed" = true ] && uv run --quiet --group dev python tests/failed_gate.py; then
  # Exit 5 (none of the ids here) is a pass under `--failed`: `conftest.py` says so.
  exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --failed
fi

local_tests=true
if [ "$remote" = true ]; then
  status=0
  uv run --quiet --group dev python tests/remote_gate.py run || status=$?
  case "$status" in
    0) local_tests=false ;;
    # The remote couldn't run: handed back, so the local round gate never runs inside the one
    # slot the remote held (567). The factory then runs `round_check`, `./check.sh --round`.
    *) exit "$status" ;;
  esac
fi

if [ "$local_tests" = true ]; then
  uv run --quiet --group dev ruff check .
  uv run --quiet --group dev ruff format --check .
  # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate.
  # The tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many
  # workers as the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with
  # `worksteal`, so a worker that runs out takes queued tests from a busy one. The summary's
  # `skipped` count is expected: the pairs of board states that can't overlap, and the `browser`
  # tests on a machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names
  # each reason.
  uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
fi
# The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
# optional factory is a plugin of its own.
claude plugin validate --strict .
claude plugin validate --strict plugins/factory
