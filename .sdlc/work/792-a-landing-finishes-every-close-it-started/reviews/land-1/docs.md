VERDICT: PASS

I found no doc that the diff makes false.

- **`docs/REFERENCE.md`:**
  - The `status` line `landed on <base>, its close unfinished: /sdlc:close NNN finishes it` matches `unfinished_said()`.
  - The `ready` key in `status --json` (`change`, `kind`, `unfinished`) matches the new JSON in `cli_status`.
  - The train line `landed, its close unfinished` and the `unfinished` field on a landed train change match `train_of()` and `_train_lines()`.
  - The already-closed-issue text matches the change to `archive()`, which the tracker and test diffs carry.
- **`plugins/factory/README.md`, `resume.md` and `steps.md`:**
  - The three agree on the `finish` step, `land <NNN> --close` and `left_unfinished`.
  - They agree on the refusal when the base no longer holds the `Close` commit.
  - They agree that close keeps an `unknown` bug in its `PROPOSALS` entry or the commit's `Sdlc-Fixes:` line, as `unknown_fixes()` does.
- **`AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md`:** The diff changes no statement in them. The new module-level helpers (`close_on_trunk`, `unknown_fixes`) sit in modules whose docstrings already cover them.

## Notes
- NIT: docs/REFERENCE.md:1894: the `status` ready-to-close paragraph is now very long, and the `ready` JSON key description sits mid-sentence {docs S low}

Done well: each new rule carries its change number (792) and names the way out of its stop. The three factory docs repeat the same facts rather than contradict each other.

I read the diffs of `docs/REFERENCE.md`, `plugins/factory/README.md`, the land skill's `resume.md` and `steps.md`, and the `scripts/sdlc.py` and `scripts/closing.py` hunks behind them. I also read the round-2 docs review and `intent.md`. I did not read `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` beyond what the prompt shows, and I ran no commands beyond reading.
