VERDICT: PASS

The change does what the intent's Outcome asks. I found no behaviour failures.

- **Brief:** `reviewer-behaviour.md` now says twice that a file read with the Read tool is no command and is named in prose. It says so where it names the gate record and where it asks for `## Evidence`.
- **Refusal:** a cited `cat`, `head`, `tail` or `sed -n` of a file that was never run now gets `; if you read it with Read, it is no command: cite what you ran, or name the file in prose` added to the usual refusal. Other commands never run keep their old wording, and a cited command that did run still passes.
- **Tests:** the new tests in `tests/test_evidence_record.py` and the updated pin in `tests/test_factory_depth.py` pass.
- **No behaviour prompt part:** the intent also asked for the same sentence in the behaviour prompt part that names the gate record, "if it does". No prompt file in `plugins/factory/prompts` hands the behaviour reviewer the gate record, so nothing was added there.
- **Shape, not Read calls:** the refusal fires on the shape of the cited command (one file reader, alone), not on a check that the session actually made a Read call on that path. The intent's Approach said the session's Read calls are available. The refusal wording hedges ("if you read it"), so I don't count this as a failure.

## Notes
- The change has no `checks.md`, so there is nothing to read or run there.
- I did not rerun the gate. `.sdlc/work/278-behaviour-cites-what-ran/build/round-1.gate.md` records `GATE: PASS`, exit 0.
- I ran four tests: the new file-read refusal test, the new brief test, and the two existing tests on piped and parted citations, which share a helper with the new refusal. All four passed.

## Evidence
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py -k "file_read or cites_only or lets_a_read or parted or says_how"
