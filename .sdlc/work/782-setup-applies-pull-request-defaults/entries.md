# 782-setup-applies-pull-request-defaults — entries

## [2026-12-31-51] [nit] Step 5 runs `allow-auto-merge` "after `setup-commit`", but doesn't say what happens when Step 4's `--check` refused and the yes approved no commit (SKILL.md says to leave `setup-commit` out then).

Raised by the code review of 782-setup-applies-pull-request-defaults, round 1: skills/setup/drafts.md:288: Step 5 runs `allow-auto-merge` "after `setup-commit`", but doesn't say what happens when Step 4's `--check` refused and the yes approved no commit (SKILL.md says to leave `setup-commit` out then). One clause saying whether the clause's write still runs would settle it

Theme: docs
Paths: skills/setup/drafts.md
Cost: S
Value: med
Raised by: 782-setup-applies-pull-request-defaults (correctness)

## [2026-12-31-52] [nit] the auto-merge clause's preview names "the whole repo" but not which repo `gh` resolved; name the `owner/repo` so the yes covers a named target

Raised by the security review of 782-setup-applies-pull-request-defaults, round 1: skills/setup/drafts.md:282: the auto-merge clause's preview names "the whole repo" but not which repo `gh` resolved; name the `owner/repo` so the yes covers a named target

Theme: robustness
Paths: skills/setup/drafts.md
Cost: S
Value: med
Raised by: 782-setup-applies-pull-request-defaults (contract)
