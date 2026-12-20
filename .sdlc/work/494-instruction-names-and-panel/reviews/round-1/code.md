VERDICT: PASS

No Critical or Required findings. Every requirement in `intent.md` has code, and R1–R4 are followed in `orienting.md`.

## Notes

- Intent coverage:
  - `instruct` and `instruct --set` read the name file and store `name` on the `line` and `set` rows, the latest winning.
  - Both copies of the ledger reader take `name`. The `test_modules.py` pins now include rows with a name, wrongly typed names, and rows with none.
  - `status --json` gives `name`, and the `status` line leads with it, the person's words indented beneath.
  - The board has a `focus-panel` above the Machine strip, one `details` row per line. Every node is still built by `h()`.
  - Tests cover each of these, including old rows with no name.
- Directions in `orienting.md`:
  - R1: no checkboxes. The three parts are named, with `---` rules between them. Focus is one line per instruction with a count or description, and a single "counts read …" line replaces `(counted)` on each line. Next is numbered 1, 2, 3 with 2.1 sub-steps, each item leading with a command in code. The example is labelled "One possible rendering, not a template".
  - R2: the three parts are separated by rules, not blank-line pages.
  - R3: only In progress and Blocked remain. A landing is in progress, and a stalled, waiting or needs-you item is blocked with the blocker said first.
  - R4: each group is a bold top-level bullet with nested items and no blank line between the groups.
- Nit (not weighted, not raised against the directions): `- NIT: plugins/factory/prompts/orienting.md:~160: the example has 2.1 as a deploy "after it lands", and its `!` command is outside the Next item's own lead command. It still reads fine. {docs S low}`
- Done well: the name is optional end to end, and the ledger only grows. A pre-name row reads as `name: null`. The board test builds the panel from the real `h()` output.
- Checks: I read `build/round-1.gate.md` (round-scoped gate, PASS, 244 s) and the diffs. I ran no tests or commands. Two read-only shell calls exited 75 for machine slots and I retried them.
- Not reviewed: the middle of the truncated diff, namely `factory.py`'s reader copy and the build `SKILL.md` text. I relied on the pinned copy tests passing in the gate. The docs reviewer covers `REFERENCE.md` and the README.
