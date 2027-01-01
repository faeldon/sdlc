# 839-gate-records-hide-what-they-should — entries

## [2027-01-02-6] [nit] pass the held `cfg` to `_accept_attempt()` so it skips one `git show` per run

Left undone by 839-gate-records-hide-what-they-should, filed as a nit when it landed: `_accept_attempt()` reads the base branch's `factory.toml` once more (`evidence_redact()`, one `git show`) for each acceptance run. `_gate_step()` takes the patterns from the `cfg` it already holds, which keeps the train's git bound. An accept caller that holds `cfg` could pass it in the same way.
See .sdlc/work/839-gate-records-hide-what-they-should/notes.md in its commit.

Theme: factory-records
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 839-gate-records-hide-what-they-should
