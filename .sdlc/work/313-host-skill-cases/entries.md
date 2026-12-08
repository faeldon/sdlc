# 313-host-skill-cases — entries

## [2026-12-08-24] [nit] A host's cases scope that times out is killed at sh only

On a timeout `_host_scope()` kills only the `sh -c` process; a child the scope started can outlive it, and on Windows `communicate()` waits for it, so the 60 s limit may not hold. Start it in its own process group or session and kill the group.
Theme: cases
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 313-host-skill-cases (contract)

## [2026-12-08-25] [bug] The land skill's fullest question says "its build check" where the script says "its slow gate"

Found by the review of 313-host-skill-cases. plugins/factory/skills/land/SKILL.md:142's template is out of date with `land_question()` (also missing its failed/skipped cases clause); the skill asks the printed question, so nothing is asked wrong.

Severity: low
Paths: plugins/factory/skills/land/SKILL.md
Theme: docs

## [2026-12-08-26] [idea] Run a host's cases scope and runner from the base branch's own tree

A host's `[cases]` `scope` and `run` run from the change's own checkout, so code they reach indirectly (a module, a map, a Makefile target, a symlink) is the change's and can still decide its own scope or verdict; 313 guards only a file the command names. Running both from the base branch's own tree (a detached worktree of the merge base), with the change's checkout as an argument, closes it, and removes the unprompted change-written code spec 313 accepted. See .sdlc/work/313-host-skill-cases/findings.md F10 and F16 in 313's commit.
Theme: cases

## [2026-12-08-27] [nit] _scope_runner_edited()'s docstring still describes the scope guard alone

Since 313 F9 `_run_host_cases()` calls it for `run` too, and `_run_host_cases()`'s docstring doesn't list that skip.
Theme: cases
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 313-host-skill-cases (context)

## [2026-12-08-28] [nit] REFERENCE's run bullet doesn't say a runner's imported code can still decide its verdict

The guard's limit and the `[review] sensitive` advice are stated for `scope` only; a module the `run` script imports can still print its own pass.
Theme: cases
Paths: docs/REFERENCE.md
Cost: S
Value: med
Raised by: 313-host-skill-cases (contract)

## [2026-12-08-29] [nit] The host run's skip reasons put the runner's last line, uncut and unquoted, into the question

`_run_host_cases()`'s "printed no Skill evals note (exit N): <last>" and "exited N: <last>" should cut and quote it as `_host_scope()` does since 313 F12.
Theme: cases
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 313-host-skill-cases (contract)

## [2026-12-08-30] [nit] The cases runner guard compares only the resolved path, so a changed symlink gets through

`_scope_runner_edited()` resolves each word and compares the target: a changed symlink to a file outside the checkout or an ignored one passes, and a word is resolved from the checkout's top whatever `cd` came first. Also test the unresolved path; 2026-12-08-26 would close it with the rest.
Theme: cases
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 313-host-skill-cases (contract)
