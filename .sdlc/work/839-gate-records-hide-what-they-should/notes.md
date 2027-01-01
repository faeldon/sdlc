# Notes

- [x] `_accept_attempt()` reads the base branch's `factory.toml` once more (`evidence_redact()`, one `git show`) for each acceptance run. `_gate_step()` takes the patterns from the `cfg` it already holds, which keeps the train's git bound. An accept caller that holds `cfg` could pass it in the same way. → nit: 2027-01-02-6
