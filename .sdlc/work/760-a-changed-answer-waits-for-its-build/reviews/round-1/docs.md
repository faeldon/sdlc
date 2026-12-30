VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:1086: the new sentence is long. "only a builder the record shows had your answer clears it, one the loop sent it to, a done patch round sent it, or, after a restart…" runs together and is hard to parse. Splitting it into a short list would read better. {docs S low}
- Done well: the README's unbuilt paragraph (~1085) and the on-disk file map (~1615) both describe the new `ANSWER: D<k>` line and the changed-default rule. The `factory.py` and `run_records.py` docstrings say the same, so the docs match the diff.
- I found nothing false in AGENTS.md, README.md, docs/CONTRIBUTING.md or docs/REFERENCE.md. None of them mentions the restart record's format or the `BUILT` rule. The restart prose at README line 975 is still true: it doesn't list the record's contents.
- I read the diff of the README, `factory.py` and `run_records.py`, the intent, and the README's restart and unbuilt passages. I ran no commands. I didn't read the tests, which are outside the docs' remit.
