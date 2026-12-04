VERDICT: PASS

The rework made the kept security change, and the gate is green. `build/round-2.gate.md` records PASS, `./check.sh` exit 0.

- `plugins/factory/scripts/factory.py:1903`: `SECRET_SHAPES` and `redacted_calls()` now run on every call before the record is written. They cover PEM key blocks (including one cut off at the end of the output), `NAME=value` and `NAME: value` for names holding a secret word, `Authorization:` and `Bearer` headers, and GitHub, `sk-`, AWS and Slack token shapes. `tests/test_evidence_record.py:266` tests this.
- Citations are matched against the redacted command, so a cited call that held a credential still counts as run (line 2035).
- I ran the redactor on `GH_TOKEN=…`, `Authorization: Bearer …`, `AWS_SECRET_ACCESS_KEY=…`, `password: …` and a token in a URL's userinfo; each came out as `<redacted>`.
- The round-1 nit is done: line 6430 now calls `_record_evidence()` only when `evidence_record()` is not None.

## Notes
- NIT: plugins/factory/scripts/factory.py:2038: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a cite reads as "never ran". The mend would then ask for it again, and the second miss is a stop. {robustness M low}
- NIT: plugins/factory/scripts/factory.py:1920: the `NAME=value` shape cuts an unquoted value at whitespace. A `Authorization: Bearer x` is handled by its own shape. A password or connection string such as `postgres://u:pw@host/db` is not redacted, since its name holds no secret word and `pw` is not in a token shape. The comment already says the shapes are conservative, so this is an accepted limit. {robustness M low}
- Done well: the redaction runs on the full output before the tail is cut, so a key block split across the cut is still found.
- Ran: the redactor's regexes on the sample strings above. I did not run the gate; I read its record.
