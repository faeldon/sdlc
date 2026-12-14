VERDICT: PASS

The end-to-end path still does what the spec says, as D1 decided it, on the rebased build.

In this worktree, with the real `claude` 2.1.346 in `auto` mode, `command_slots()` gave these results:

| Settings | Result |
| --- | --- |
| Real settings (the worktree's and main checkout's narrow Bash `allow` rules) | per-command |
| An extra user-level `allow` rule | per-command |
| A user-level `deny` rule | whole-session |
| A user-level `ask` rule | whole-session |
| A user-level file whose rules can't be read | whole-session |

## Notes

- **`checks.md`, `## The docs state the recorded finding`:** I expect exit 0. I didn't run the block or copy it; I searched the three files for its phrases with my own command.
  - The finding's sentence with `2.1.346` appears three times in `factory.py`, which meets the "at least 3" count. It also appears once each in the factory README and `docs/REFERENCE.md`.
  - The README has the `deny` or `ask` wording, and REFERENCE has it with "whatever the finding".
  - `RULES_MATCH = "command"` is on its own line.
  - Neither the old claim nor the opposite finding appears in any of the three files.
  - The block only reads, so it should leave the tree as it found it.
- **Gate:** `build/land-1.gate.md` records PASS for `./check.sh`, with the tree unchanged. I didn't run it again.
- **Named tests:** the capture, finding, rules and fallback tests I selected in `tests/test_machine.py` passed (82 tests).
- **Not covered:** I started no factory agent session and no paid `claude -p` capture, so the fixture's recorded runs weren't reproduced. Checking a real factory build's machine use after landing is still the person's step in the spec's Verification.
- **Working tree:** `git status` shows modified and untracked files under the change folder's `build/` and `runs/`. I edited none of them.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.abzhUKxiUz/plan.py <tmp>/tmp.abzhUKxiUz
$ uv run --group dev pytest -q -p no:xdist -p no:cacheprovider tests/test_machine.py -k "capture or keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or read_for_bash_rules or every_settings_source or settings_env_prefix"
