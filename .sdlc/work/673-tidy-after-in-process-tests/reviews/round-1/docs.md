VERDICT: PASS

The diff changes `_host_scope()`'s internal wait and tightens a test-only guard. It touches no command, flag, key, path or default that a named doc states. The nearest doc is the in-process paragraph in `docs/CONTRIBUTING.md` (about lines 127–140). It says "A test there that starts `sdlc.py` or `factory.py` as a process fails as it starts". That is still true, and the `sh -c` refusal is a narrower case of it. I added no CHANGE for it, since it restates what the code already does.

## Notes
- NIT: docs/CONTRIBUTING.md:134: the guard paragraph could say that an `sh -c` command naming either script is refused too {docs S low}. The code docstring on `_script_argv` already says this, so it is optional.
- Done well: the `_host_scope()` docstring was updated with the code change (`_communicate_whole()` now handles the timeout and Ctrl-C). The `_script_argv` docstring was updated the same way.
- I read AGENTS.md, README.md, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, which I searched for `in_process`, `_Guarded`, `_host_scope` and `communicate_whole`. I also read `intent.md` and the diff of `scripts/sdlc.py` and `tests/in_process.py`. I did not read the test-file diffs.
