VERDICT: PASS

The spec's end-to-end path works. A reply citing `cd <dir> && X`, for a session that ran only `X`, returns no problem. A command the session never ran is refused and named.

I filed replies against made-up session records and judged them with `evidence_problems()`:

- **Accepted, as intended:**
  - a command cited from inside a longer call
  - a chain whose commands ran as separate calls
  - doubled backslashes
  - a command inside a `$(…)`, for the behaviour role
- **Refused, as intended:**
  - **Never ran:** text that only appears as an argument, comment, quoted string or heredoc line.
  - **Exit hidden:** a failed or unknown exit behind a pipe, before a `;`, or behind `||`.
  - **Failed:** a red run cited as written, even with a later green run elsewhere, and a chain with one red or missing command.
  - **Other:** a red run that a printed `$ ` line could have hidden, a run with no exit, a missing or empty `## Evidence`, and a `! ` citation of a green run.

## Notes

I ran no check from `checks.md`. I expect all four to pass:

- **The committed records replay:** pass. The landing's accept record, for the same build as the green gate (`build/land-1.gate.md`, full `./check.sh`), shows 0 citations newly refused and 0 refused though they ran.
- **The wording rules are gone:** pass. None of the listed names is among `evidence.py`'s definitions, and the accept record shows it going from 1762 to 1554 lines.
- **The prompts are shorter:** pass. The diff removes the wording lessons from the three prompts and `mend.md`, and the accept record shows 7326 words down to 6188.
- **The docs match:** pass. The diff takes the three rules out of the factory README, and `docs/REFERENCE.md` now says `copied` comes only from earlier changes.

Two lines in my probe output, "cd quoted newline" and "chain newline one red", came from how I wrote the probes and are not faults. A reply's citation ends at its first line unless a quote, heredoc or trailing `\` keeps it open, so only the first line was judged.

The suite's result is the gate record's. I did not rerun any tests.

## Evidence

```
$ uv run --group dev python <tmp>/tmp.9hrW4zUznh/e2e.py
$ git diff 6ccce588ee5cd09afe398d0cb4bf3f8187eb20f9...HEAD -- plugins/factory/agents plugins/factory/prompts plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills plugins/factory/scripts/factory.py
```
