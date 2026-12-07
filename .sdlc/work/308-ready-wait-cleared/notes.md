# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEPS` in `landing.py`), and that stops nobody. This change only leaves `precheck`'s attempts out of the count. → bug: 2026-12-08-10

- [x] behaviour: plugins/factory/scripts/landing.py:558: a change that is shipped but not committed still shows its checks as `passed` after `checks.md` is edited and not run. After a passed `precheck` and a refused commit, I changed the check to `false`. `land-check` showed `passed: true`, no signals and `clear: true`. `land 001 --by auto` then committed with `Sdlc-Landed: by=auto`, and the train's next step was `close`, so the new command never ran. R12 says a record is stale when `checks.md` changed since it, and its checks then show unpassed. Fix: while the commit has failed, still require `checks.md` and the build to match what the `PASS` ran on (for example, `accept_build()` keeps giving the uncommitted digest while `_commit_failed()`; I haven't tried this). Add a test that edits `checks.md` after the refused commit, runs no `accept`, and expects the checks unpassed and `auto` refused. → dropped: fixed in round 6, where `accept_build()` keeps the uncommitted digest after a refused commit and `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed` covers it

- [x] pre-existing: plugins/factory/scripts/landing.py:1630: `_land_readiness()` asks for `accept` only at `stage: test`. So `land --by person` on a change shipped with its commit refused would commit even with its checks unpassed. This change leaves that condition as it was, and `auto` is refused by the signal. I found this by reading the code and did not run the `--by person` case. → seed: 2026-12-08-11
