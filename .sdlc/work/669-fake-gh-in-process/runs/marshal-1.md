I've put 670 first and 669 second.

- **Neither depends on the other.** The prompt lists no dependencies, and 669's `intent.md` has an empty `depends_on:`.
- **The overlap doesn't decide it.** Each change overlaps the other, on `docs/CONTRIBUTING.md`, `pyproject.toml`, `tests/test_pr_reading.py` and `tests/test_remote_gate.py`.
- **669 is the riskier one, so it goes last.** It is the larger change (+1186 −483 against 670's +747 −320) and the only one that edits a sensitive path, `scripts/trackers/github.py`. 670 touches only tests and docs.

No change has become ready since the train began, so there is nothing to add.

RULING: ORDER 670-tests-fewer-launches-one-parse-no-clock-waits, 669-fake-gh-in-process
WHY: The two overlap each other and neither depends on the other, so the tiebreak is size and risk. 669 is larger and edits the sensitive scripts/trackers/github.py, so it goes on top, after 670, which changes only tests and docs.
