- KEPT: code: C1: plugins/factory/scripts/factory.py:8867: `"\n"[:1].isspace()` is true, so a blank line after a finding puts the `CLARIFIED FROM:` sub-line after the blank. It ends up under the next entry instead of its own finding.
- KEPT: docs: C2: docs/REFERENCE.md:909: the *Your instructions* paragraph omits the `clarified from:` line that `instruction_line()` now prints. The text at line 909 doesn't list it.
- KEPT: docs: C3: docs/REFERENCE.md:2478: the *Directions* bullet opens as if the line holds only the person's words, but `--clarified` now changes that.

## Notes
I ran no tests. I read `cmd_tell` and `ledger_risk`, and checked the REFERENCE.md text at lines 905-912 and 2476-2482. Line 2517 already mentions `clarified_from`, which prints as `clarified from:`.

`ledger_risk` uses the same `[:1].isspace()` test, so a blank line already ends its walk the wrong way. Whether to change it too is the builder's call, and the C1 test should settle it.
