VERDICT: PASS

## Notes

- **Check 1, the four markers in `docs/FEATURES.md`:** I expect it to pass. Each of the four `grep -qF` lines matches exactly one line in the file.
- **Check 2, the keep verdicts in `evaluation.md`:** I expect it to pass. Each of the four `### Verdict on …` headings is followed by `**Keep.**`.
- The change adds no code and no end-to-end command, and the intent names no path to run. The closest runnable path is the checks' own conditions, which I ran as reads and not as the checks themselves.
- `docs/FEATURES.md` still marks `command:ship` and `command:steward` as `unevaluated`, as the intent requires.
- I did not run the suite. The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, exit 0).
- I did not re-check the `notes.md` claims against `main`. They are all ticked and have seeds filed.

## Evidence

I read `intent.md` and `checks.md`, and the diff against `b34c5f3c`. The diff touches only the change's own folder and `docs/FEATURES.md`. In `FEATURES.md`, four `unevaluated` markers became `keep`: `command:code-review` on `/sdlc:ship`, `command:code-review` on `/sdlc-factory:build`, `command:simplify` on `cost`, and `command:security-review` on `ship-security`.

I ran the four `grep -cF` patterns copied from `checks.md` as read-only counts. Each printed 1. I also ran the four `grep -qzE` verdict patterns against `evaluation.md`. All four printed `ok`. These were read-only greps and did not run the checks through `accept`.

`skills/ship/` and the factory's prompts are unchanged, since the diff lists no such files.
