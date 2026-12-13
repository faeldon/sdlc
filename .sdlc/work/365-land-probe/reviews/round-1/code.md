VERDICT: PASS

I found no Critical or Required problem. R1–R13 each have code, and each has a test that would fail without it. R14 is covered by the round gate, which passed (`Scope: round`); the full `./check.sh` runs at landing.

## Notes

- NIT: plugins/factory/scripts/landing.py:930: `run_probe()` takes the base branch's name from `factory._base(worktree)`, which reads `[git] base` from the change's own `.sdlc/config.toml`. A change that points it at another local branch would pick the tree its probe runs from. The design and `sdlc.py`'s `[cases] scope` both use the main checkout for this, so find `home = factory.main_checkout(worktree)` first and use `factory._base(home)` for the name, merge base and commit. {robustness S med}

**Done well**
- `probe_answer()` is a pure function, so the parsing cases are portable and need no process.
- The helpers copied from `sdlc.py` are pinned by a source comparison.
- A `probe` key appears only on a flagged change, so output with the key unset is unchanged.
- The tests cover the grandchild kill on timeout, a checkout path with a space, and that no temp tree is left behind.
- The new host command runs only where its answer is read: `land-check` and the `--by auto` recheck.

**What I ran:** I read the intent, spec, plan, gate record, source, test and docs diffs, and the matching `_host_scope()` and `_base()` code. I ran no tests; the nit comes from reading the code.
