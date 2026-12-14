- KEPT: docs: C1: plugins/factory/README.md:209: the list of signals that stop a batch passing itself leaves out an unread finding, which makes the landing ask; add "a finding no person has read," after "an open or assumed decision,"

## Notes

- I ran `git status`, `git diff --stat`, `git diff plugins/factory/README.md` and searches and line reads over the named files. I ran no tests.
- C1 holds in the code. `land_signals()` (`plugins/factory/scripts/landing.py:1143-1147`) leaves findings out of `open` and adds its own `finding` signal, `a finding no person has read: D<n>`. The README list at lines 208-215 names no finding, and the new "A finding reaches you at once" paragraph doesn't mention the landing either.
- I read the prompt's `Settled:` entries as earlier rounds' answers, not changes to judge again, so C1 is the only one answered. From what I read, the two `landing.py` fixes, the `REFERENCE.md` board sentence and a marker test (`tests/test_machine.py:1591`) are present.
