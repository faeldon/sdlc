Those files live under plugins/factory; the test passed covering them.

VERDICT: PASS

## Notes
- No `checks.md` exists for this change, so there is nothing to read or run.
- The spec names no command a person would run. I ran the closest path, the named tests for R1–R9. They cover the version in the ledger, the builder's prompts, the mismatch comparison, the one reviewer told, the prompt parts, and the five files that name the version line.
- The gate record `build/round-1.gate.md` shows `GATE: PASS` on `./check.sh`. I did not rerun the gate.
- My `grep` for the version wording used the wrong paths (`agents/` and `skills/` at the repo root; the files are under `plugins/factory/`). It found nothing there, so I did not check the five files' wording by hand. The passing `test_the_version_line_is_named_where_it_is_read` is the evidence for R9.

## Evidence
$ cat .sdlc/work/274-decision-records-version/build/round-1.gate.md
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_decisions.py tests/test_prompts.py -k "version or prompt_file or prompt_part"
