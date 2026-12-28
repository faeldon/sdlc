VERDICT: PASS

The change does what the intent says, and I found nothing that fails.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The intent is Tier 1 and names no command path beyond `agent <NNN> --task build`. I ran the change's own tests, which drive that path with the `_claude()` stand-in.
- I ran no gate or full suite. The gate record `build/round-1.gate.md` says `GATE: PASS` (`./check.sh --round --remote`, Scope: round, exit 0).

## Evidence
I read the diff against the rebase point. `cmd_agent()` now resumes the builder through `report_again()` in `factory.py`. It does so only when all of these hold:
- the last session in `runs/builder.sessions` is recorded in `runs/failed-builds` as `<session> <round>`;
- no `build/round-<N>.md` is filed;
- that round hasn't already been marked `resumed`.

`runs/failed-builds` is vouched through the ledger. A forged or edited file resumes nothing, and `mark_failed_build()` refuses to append to a file the script didn't write. A new `report-again` part in `prompts/build.md` tells the session its report wasn't filed and to give it again. The README documents the behaviour and the new file.

I ran two tests with `pytest`:
- **`test_a_failed_build_resumes_its_session_once_for_the_report` and `test_a_failed_build_s_resume_files_its_clean_reply`:** both pass. The first covers the first failed build, whose `--task build` uses `--session-id`. A second `--task build` then uses `--resume <failed id>` with the "ended before its report was filed" prompt. If that resume fails too, a third `--task build` uses a fresh `--session-id`. The second test shows a clean resumed reply is filed as `build/round-1.md` under the same session id.
- **`test_prompts.py -k report`:** the new `build-report-again` prompt case passes, with its fixture in `tests/prompts/build-report-again.txt`.

These are the paths the intent's Outcome lists. The code only touches the build task's resume choice, so other tasks keep their current behaviour.
