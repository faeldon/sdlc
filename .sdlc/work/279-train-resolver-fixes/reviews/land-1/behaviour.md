VERDICT: PASS

The change does what the intent says. The two briefs gain the Edit-tool sentence. A resolution check that finds only a sed backup names it and says to delete it. A later successful step clears `failed`.

## Notes
- **checks.md, the one check.** I expect it to pass. Both briefs contain the exact sentences it greps for: `Edit with the Edit tool, never \`sed -i\`` in resolver.md and `Edit files with the Edit tool, never \`sed -i\`` in builder.md. I did not run it.
- **Gate.** The record shows `GATE: PASS` on `./check.sh`, exit 0, tree unchanged.
- **Tests.** I ran the backup, failed and continue tests in `tests/test_train.py`, and all 6 passed. They are the tests named in the intent's Outcome: a resolution with a `-E` backup is refused naming it, and after the backup is removed and `resolve --continue` runs, `train` goes on and does not read `eject`.
- **Ejection.** `_train_cleared` reads the train fresh and clears only `failed` and a `refusal` fault, so an ejection the person chose is not undone. This follows from reading the code. I did not run a test for it.
- **Open question.** The intent asks whether the script should delete a recognised backup itself. The change only names it. The intent's Outcome says "naming the backups to delete", so this fits.

## Evidence
$ cat .sdlc/work/279-train-resolver-fixes/build/round-1.gate.md
$ uv run --group dev pytest tests/test_train.py -q -k "backup or failed or continue"
