# Decisions

- [x] D1 (security round 1, default): Add `tests/remote_gate.py` to `[review] sensitive`? Assuming yes. → decided: the assumed default, confirmed
  - OPTION: yes — it is the only code in the repo that pushes with the person's `gh` credential and nothing asking first, and its exit is what the round gate reports. A later change that points its push somewhere else, or makes `shard` always pass, gets the deep review, as edits to `check.sh` and the workflows already do. Cost: one more path that triggers the deep review.
  - OPTION: no — the landing's full local `./check.sh` still judges what lands. Cost: changes to the push and credential code get only the ordinary review.
  - WHY: the config's own reason for listing `check.sh` and `.github/workflows/` ("the gates themselves") covers this helper too, and it adds a credentialed push those paths don't have.
  - REASON: policy
