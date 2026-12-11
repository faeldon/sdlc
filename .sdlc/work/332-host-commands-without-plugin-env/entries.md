# 332-host-commands-without-plugin-env — entries

## [2026-12-11-2] [bug] A host's git hook run by the scripts' own git calls still gets the plugin's Python

Found by the review of 332-host-commands-without-plugin-env.
pre-existing: [correctness] scripts/closing.py:791: the scripts' own git calls (this commit loop, ship's commit, `rebase --continue`, the push) still inherit the plugin's environment. A host's git hook that calls a bare `python` therefore still gets the plugin's interpreter. The spec's R4 covers only `_sh(...)` children, so this is for a later change: give the git calls that fire hooks `host_env()`.

Severity: high
Paths: scripts/closing.py, scripts/sdlc.py
