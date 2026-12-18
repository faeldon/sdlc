VERDICT: PASS

All three round-1 CHANGE findings were made in the rework:
- **R11 push test:** `test_release_pushes_the_base_branch_then_each_tag` now runs both ways against a bare remote. With `git.push = ["release"]`, the remote holds the base branch commit and all four tags. Without it, the remote is unchanged. Reverting the push loop in `cmd_release` would now fail it.
- **`portable` marks (R17):** the tests that need no shebang fake carry the mark. The three that run a host `sh` command (`after_bump` or `publish`) say in their docstrings why they don't.
- **`REFERENCE.md` sample:** the `[[release.unit]]` block now follows `due_after_days` and ends the `[release]` sample, just before `[retro]`.

## Notes
- NIT: tests/test_nits.py:212: The loosening still anchors `inbox` and `nit_` at a word start along with `nits`; only `nits` needs it, so keep the other words as plain substrings {tests S low}
- NIT: scripts/sdlc.py:13457: `print_status` still builds the list with `c not in untouched`, which compares whole dicts and is quadratic. Split `rel["changes"]` once, by the `units` key {refactor S low}
- NIT: skills/release/SKILL.md:112: After `release one unit alone`, the skill doesn't say the repeated question's answers drop that option. Say so {docs S low}

Done well: the push test asserts on the remote's actual refs, not only on the `done` list. The docstrings name why a test isn't `portable`.

I ran no tests or commands. I read the diff and the test file only. The first command attempt exited 75 for the machine's slots, and the retry was a read-only grep and diff that ran.
