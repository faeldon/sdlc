# Decisions

- [x] D1 (builder round 1, finding): Nit 2026-12-26-39's "a run that errexit stopped before its capture" happens only under bash 3.2 (macOS's `/bin/bash`). The Bash tool's `eval … && pwd -P` is an `&&` list, where zsh and bash 4+ ignore errexit, so the capture runs and records the true exits. An `exit` before the final pipeline, or a busy refusal, still leaves the key alone everywhere, and R5 covers those. → decided: seen at landing
