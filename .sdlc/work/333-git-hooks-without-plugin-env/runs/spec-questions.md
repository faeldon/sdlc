
Resolved:
- **All git calls or only those that fire hooks?** All of them. `core.fsmonitor` runs a hook on
  index reads and `reference-transaction` on every ref update, so "fires a hook" can't be told
  from the verb, and a rule of "every call" is the one a static AST test checks
  (`test_every_git_call_gets_git_env`, built like 332's `test_every_core_host_command_gets_host_env`).
- **Factory: `host_env()` copy or `child_env()`?** A pinned `git_env()` copy in `factory.py`, built
  on its existing pinned `host_env()`, not `child_env()`. `take_markers()` has already removed the
  loops' markers from `os.environ` (factory.py:5439), and `test_every_host_command_gets_child_env`
  already exempts git children.
- **Does the memo's environment-free key still hold?** Yes. `git_env()` gives the same answer for
  every call within one process, and the memo lives within one command (`git_memo()`), so the key
  `(root, kind, args)` is unchanged (R7).

Left for the person:
- **`trackers/github.py`'s `git remote -v`.** The draft exempts it by name, since it is a config
  read that fires no hook and a tracker can't import `sdlc.py`. The alternative is a third pinned
  `host_env`/`git_env` copy in that tracker: no exemption, at the cost of one more copy to keep
  pinned.
- **No `Nits taken in:` line.** This change fixes bug 2026-12-11-2 (the intent's `fixes:`) and takes
  in no nits. If the register holds a nit you want folded in, name it and it becomes a requirement.
