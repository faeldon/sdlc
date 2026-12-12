ACCEPT: PASS

## Attempt 1

Held: The decision-alternatives tests take EVIDENCE from factory_helpers: `grep -q '^from factory_helpers import EVIDENCE$' tests/test_decision_alternatives.py && ! grep -q '^EVIDENCE = ' tests/test_decision_alternatives.py` isn't read-only: `!` isn't a read-only program the list names
Build: f8bcfed34f41b4bf
By: precheck

- held: The decision-alternatives tests take EVIDENCE from factory_helpers: `grep -q '^from factory_helpers import EVIDENCE$' tests/test_decision_alternatives.py && ! grep -q '^EVIDENCE = ' tests/test_decision_alternatives.py` isn't read-only: `!` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: f8bcfed34f41b4bf

- The decision-alternatives tests take EVIDENCE from factory_helpers: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: a67aa3366f84d3a2
By: train

- The decision-alternatives tests take EVIDENCE from factory_helpers: exit 0, passed
    (no output)
