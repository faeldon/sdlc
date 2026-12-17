# Notes

- [x] The `tell` tests in `tests/test_factory_edits.py` (378, 412) fail when the suite runs inside → nit: 2026-12-17-18
  a factory agent's session, which has `SDLC_FACTORY_AGENT_SESSION` set, so `tell` refuses. They
  pass with it unset. A conftest fixture that unsets it for the tests would let a builder run them
  as they are.
- [x] `UNRUN_FORGED` says "remove it, then rerun", which doesn't fit a note that is missing. Done
  in round 2: a note the ledger once vouched for, edited or gone, is `UNRUN_CHANGED`, which says to
  restore the copy `runs/edited.md` names, or ship by hand.
