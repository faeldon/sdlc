# 353-tests-ignore-global-git-config — entries

## [2026-12-13-9] [nit] git's default global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and `attributes`, else `~/.config/git/…`) are still read, because an empty `GIT_CONFIG_GLOBAL` doesn't turn them off.

Raised by the code review of 353-tests-ignore-global-git-config, round 1: tests/conftest.py:28: git's default global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and `attributes`, else `~/.config/git/…`) are still read, because an empty `GIT_CONFIG_GLOBAL` doesn't turn them off. A person's global ignore could still change a test's `git status` or `git add`, and the intent's open question names "a global ignore". Fix by setting `core.excludesFile` and `core.attributesFile` to empty files in the config the fixture writes. This rests on git's documented defaults; I didn't run it.

Theme: robustness
Paths: tests/conftest.py
Cost: S
Value: med
Raised by: 353-tests-ignore-global-git-config (correctness)
