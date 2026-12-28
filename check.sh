#!/usr/bin/env bash
# Everything that says whether this plugin is correct. Fail-fast: a step that fails stops the rest,
# so a green finish means every step ran and passed.
set -euo pipefail
cd "$(dirname "$0")"

# `--round` is a factory build round's gate (445), which this repo's `[commands] round_check`
# runs here or, with `--remote` below, on GitHub Actions: the same
# steps, with pytest told `--round`, which leaves out the slow scratch-repo tests
# `tests/round_gate.py` names unless the round's changed paths (`SDLC_CHANGED`) hold one of their
# triggers; and, with a current impact map (`impact-map.json` in the git common dir, built by
# hand within two days, from a checkout whose base branch is current, while no gate runs:
# `uv run --group dev --with coverage python tests/impact_map.py build`), every test none of
# whose reads the round changed (`tests/impact_gate.py`, 657), on the runners too. `--rest` (484)
# is pytest alone, told `--rest`, which runs exactly what `--round`'s `TRIGGERS` leave-out left
# out for the same `SDLC_CHANGED`, never what the map cut: a landing's `[commands] land_rest`,
# which this repo no longer sets (565, 657), so it runs by hand. `--failed` is this repo's `[commands] bisect_check` (564): a
# bisected prefix of a landing train whose tip's gate was red, told that gate's record
# (`SDLC_RED_GATE`, attempt `SDLC_RED_ATTEMPT`). When `tests/failed_gate.py` can name the test ids
# that failed there, pytest alone runs, told `--failed`, which keeps only those ids; when it can't
# (a failure outside pytest, an error, fewer ids than pytest's count, a remote gate's failures
# block cut short, no record), every step runs,
# as a plain run. Its pass settles only the bisect: the train's tip is always gated by `check`
# (or `land_remote`). Run plainly, as CI and ship run it, and as every landing runs it when its
# remote can't run, nothing is left out.
# `--remote` runs a gate on GitHub Actions on the private gate mirror (565, 572), the lint, the
# format check and pytest there; its 0 leaves only the validates to run here, and any other exit
# is this one's, run nothing after it: 75 (the remote couldn't run) hands the gate back, which
# the factory then runs here as the local command on a gate's share, and a person by hand. The
# factory's gate record names the remote that decided an attempt on its `Remote:` line.
# `--round --remote` is this repo's `[commands] round_remote` (567), `tests/remote_gate.py run`,
# `pytest --round` there, handed back to `round_check`, `./check.sh --round`. `--remote` alone is
# its `land_remote` (572), `run --full`, the whole of pytest across the runners' shards, handed
# back to `check`, `./check.sh`. `--failed --remote` is its `bisect_remote` (572): it asks
# `tests/failed_gate.py` first, as `--failed` does; with ids it runs `run --failed`, those ids
# alone on the runners, and returns its exit with no other step; with none, every step a plain
# `--remote` runs; 75 is handed back to `bisect_check`, `./check.sh --failed`. With the round
# gates and the landing's remote, nothing runs the whole suite on macOS before a change lands
# unless a remote can't run. Every form but `--rest` and `--failed` with ids runs the static tests
# `tests/static_gate.py` names first (646), after ruff here and before any pytest run or remote;
# under `--remote` their red is handed back as 75, the remote never started. Any other argument is
# refused before a step runs.
round=()
rest=false
failed=false
remote=false
case "$#:${1-}:${2-}" in
  0::) ;;
  1:--round:) round=(--round) ;;
  1:--rest:) rest=true ;;
  1:--failed:) failed=true ;;
  1:--remote:) remote=true ;;
  2:--round:--remote) round=(--round); remote=true ;;
  2:--failed:--remote) failed=true; remote=true ;;
  *) echo "usage: ./check.sh [--round [--remote] | --remote | --rest | --failed [--remote]]" >&2
     exit 2 ;;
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
  # The ids alone, on the runners, the helper's exit this one's, 75 included (572).
  if [ "$remote" = true ]; then
    exec uv run --quiet --group dev python tests/remote_gate.py run --failed
  fi
  # Exit 5 (none of the ids here) is a pass under `--failed`: `conftest.py` says so.
  exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --failed
fi

if [ "$remote" = false ]; then
  uv run --quiet --group dev ruff check .
  uv run --quiet --group dev ruff format --check .
fi
# The static tests `tests/static_gate.py` names (646), in about 2 s, before any pytest run or
# remote gate, so a red one ends the check before the suite or the remote starts. No xdist: the
# set is too small to spread. Under `--remote` its red is handed back as 75, with the line
# `remote_gate.py` prints for one, so no gate record names a remote that never started: the
# factory runs the local command, whose own static step then decides the attempt.
if [ "$remote" = true ]; then
  if ! uv run --quiet --group dev pytest -q -p no:cacheprovider --static; then
    here="./check.sh"
    if [ ${#round[@]} -gt 0 ]; then here="./check.sh --round"; fi
    if [ "$failed" = true ]; then here="./check.sh --failed"; fi
    echo "The remote gate couldn't run: the static tests are red here, so the remote wasn't" \
      "started. The gate to run here: $here."
    exit 75
  fi
else
  uv run --quiet --group dev pytest -q -p no:cacheprovider --static
fi

local_tests=true
if [ "$remote" = true ]; then
  # The round's pytest there, or, for a landing or a bisect that named no ids, the whole of it.
  mode=(--full)
  if [ ${#round[@]} -gt 0 ]; then mode=(); fi
  status=0
  uv run --quiet --group dev python tests/remote_gate.py run ${mode[@]+"${mode[@]}"} || status=$?
  case "$status" in
    0) local_tests=false ;;
    # The remote couldn't run: handed back, so the local gate never runs inside the one slot the
    # remote held (567). The factory then runs the local command: `round_check`, `check` or
    # `bisect_check`.
    *) exit "$status" ;;
  esac
fi

if [ "$local_tests" = true ]; then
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
