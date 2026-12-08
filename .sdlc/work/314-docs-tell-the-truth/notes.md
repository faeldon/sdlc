# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: [correctness] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script also run host commands. It should say it is the one function for the check and the build. → bug: 2026-12-08-13
- [x] pre-existing: plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls itself "the one place this script runs a host's command", the same claim this change corrects in `landing.py`'s docstring, the README and REFERENCE.md. `_run_setup()` and `shots()` also run host commands. → dropped: duplicate of the `_run_check()` docstring bug filed from the first item
- [x] pre-existing: plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command", but `_run_setup()` and `shots()` run host commands from the same script → dropped: duplicate of the `_run_check()` docstring bug filed from the first item
- [x] pre-existing: guide/process.md:292: says `/sdlc:ship` reruns a change's `checks.md` check before it commits, and leaves out the factory landing's `factory.py accept` → seed: 2026-12-08-14
- [x] pre-existing: [context] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script run host commands too. This is the same false sentence the change fixes in `landing.py`'s docstring. → dropped: duplicate of the `_run_check()` docstring bug filed from the first item
- [x] pre-existing: [context] docs/FEATURES.md:166: the `checks.md` entry says each block is one "ship reruns before it commits". A factory change's checks are rerun by `factory.py accept` at its landing, which is the case the change adds to `templates/checks.md`'s note. → bug: 2026-12-08-15
