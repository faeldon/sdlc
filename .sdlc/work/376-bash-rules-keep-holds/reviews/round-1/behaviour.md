VERDICT: PASS

The end-to-end path does what the spec says, as directed by D1. In this worktree, with `claude` 2.1.346 in `auto` mode, `command_slots()` returned a per-command plan although both the worktree's and the main checkout's settings hold narrow Bash `allow` rules. Adding a user-level `allow` rule kept per-command holds. A user-level `deny`, `ask` or unreadable settings file brought back the whole-session hold.

## Notes

- **`checks.md`, `## The docs state the recorded finding`:** I expect exit 0, from reading it against the diff; I didn't run it.
  - The finding's sentence with `2.1.346` appears three times in `factory.py`: the comment above `RULES_MATCH` and the docstrings of `bash_rules()` and `command_slots()`. It also appears once each in the factory README and `docs/REFERENCE.md`.
  - The README and REFERENCE both carry the `deny` or `ask` wording it looks for.
  - `RULES_MATCH = "command"` is on a line of its own.
  - The diff removes the old opposite claim, and I saw no new one in it.
  - The block only reads, so it leaves the tree as it found it.
- **Gate:** `build/round-1.gate.md` records PASS with `Scope: round`. I didn't run it again.
- **Named tests:** the capture, finding, rules and fallback tests I selected in `tests/test_machine.py` passed (82 tests).
- **What the end-to-end run covers:** it calls `command_slots()` directly on this worktree, with the real `claude --version` and real settings. I started no factory agent session and no paid `claude -p` run, so the fixture's recorded runs weren't reproduced. Checking a real factory build's machine use after landing is the person's step in the spec's Verification.
- **Wording, not a behaviour failure:** the README says that with a `claude` older than 2.1.346 "a Bash `allow` rule would fall back there too", and REFERENCE has a similar clause. A `claude` that old holds the whole session with or without rules (`version < COMMAND_SLOTS_FROM`), so the clause adds nothing and may confuse.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.xlKgxeJOom/plan.py <tmp>/tmp.xlKgxeJOom/cfg2
$ uv run --group dev pytest -q -p no:xdist -p no:cacheprovider tests/test_machine.py -k "capture or keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or read_for_bash_rules or every_settings_source or settings_env_prefix"
