#!/usr/bin/env bash
# A stand-in, not a gate of its own: whatever its environment holds, it runs `check.sh`, the whole
# gate. A factory build round runs the base branch's `[commands] round_check` from the change's
# worktree, so this file stays while any base branch still names it; delete it once none does.
set -euo pipefail
cd "$(dirname "$0")"
exec ./check.sh
