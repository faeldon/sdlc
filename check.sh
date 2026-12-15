#!/usr/bin/env bash
# Everything that says whether this plugin is correct. Fail-fast: a step that fails stops the rest,
# so a green finish means every step ran and passed.
set -euo pipefail
cd "$(dirname "$0")"

uv run --quiet --group dev ruff check .
uv run --quiet --group dev ruff format --check .
# No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
# tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
# the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
# worker that runs out takes queued tests from a busy one. The summary's `skipped` count is
# expected: the pairs of board states that can't overlap, and the `browser` tests on a machine
# without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal
# The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
# optional factory is a plugin of its own.
claude plugin validate --strict .
claude plugin validate --strict plugins/factory
