The order should be 680 first, then 679. Neither change overlaps the other and neither depends on the other, so the rule comes down to size and risk.

- **680** is small (+12 −20), touches no sensitive paths, and only changes the static-set test and CONTRIBUTING.md.
- **679** is much larger (+215 −20) and edits two sensitive files, `plugins/factory/scripts/landing.py` and `scripts/closing.py`.

Putting 680 first lets it close on a green tip without waiting on 679's riskier landing code. No change has become ready since the train began, so there's nothing to add.

RULING: ORDER 680-static-set-drops-its-cpu-budget, 679-broken-base-config-refuses-a-landing
WHY: no overlaps or dependencies between them, so the small, non-sensitive 680 goes first and the larger 679, which edits the sensitive landing.py and closing.py, goes last
