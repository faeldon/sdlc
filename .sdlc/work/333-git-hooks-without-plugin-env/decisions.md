# Decisions

- [x] D1 (approver round 2, look): tests/test_modules.py: test_each_git_call_keeps_its_overrides — it pins where `GIT_EDITOR` is set and where `git_env()` receives it, but not the calls that pass it between the two, so a landing rebase could lose it with the static tests still green → decided: seen
- [x] D2 (approver round 2, look): reconsider the approach — The code is right as built, so decide whether to add the one missing assertion by hand or land with it carried as a seed, rather than run another round of the same. → decided: seen
