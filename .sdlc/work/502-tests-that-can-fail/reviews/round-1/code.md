VERDICT: PASS

I found no Critical or Required problems. I read the diff, the tests, the change's notes and the gate record, and I ran nothing. The round gate (`./check.sh --round`) is green, exit 0.

- **Correctness:** R1 to R20 each have code and a test that can fail.
  - R15's behavioural test of release, publish and measuring runs with raising stand-ins for the register's three readers. It also has a read guard on the register file and a `reads` list, so a swallowed error is still caught. Its control shows `analyze()` trips the same stand-ins.
  - R16's `_open_change_names()` is held to `analyze()["open"]` by an equality test. That test covers open, shipped, dropped, no-stage, unparsable-YAML and no-intent folders.
  - R17 records `_GIT_MEMO` at each `git add` and `git commit`, with an outer-memo control.
  - R13 runs `check.sh` against logging stand-ins for `uv` and `claude`. It covers a plain run, `SDLC_CPUS=3`, `--round`, and each of the five steps failing in turn with nothing after it logged.
  - R14's record mode writes the copy and then fails, and the helper is tested on a `tmp_path` copy.
  - R5 moves the status line into `statusLine()` in the cards section, and what the page shows is unchanged.
- **Mutation checks:** `notes.md` holds a `## Can it fail` table with a mutation for each of R1 to R12, and for R13 to R17. It also holds the before and after counts (7527 tests in 539s, 7536 in 453s) and a `## Drifted tests` section.
- **Contract:** AGENTS.md's release-and-register rule now holds in the code, so its citation stays true unedited. `check.sh` is tested and not edited. 429 R12 is narrowed as the spec's Contracts section says.
- **Readability and cost:** the new helper is small and reuses `change_dirs()` and `frontmatter`. Nothing in the diff is speculative.

- DECISION: [default: spec] (D1, builder) `_open_change_names()` parses `stage:` with `frontmatter.load`, as `load_change()` does, and not with `frontmatter_list()` as the spec's Design says. I agree with the default. R16 requires the new list to equal `analyze()["open"]`, and only the same parse guarantees that. The unparsable-YAML test case pins it.
  - OPTION: parse as `load_change()` does — exactly `analyze()`'s rule, so the two can't part
  - OPTION: `frontmatter_list()` text read — the Design's wording, but an intent whose YAML won't parse and says `stage: shipped` would be closed to release and open to `analyze()`
  - WHY: R16's equality requirement holds for every folder only with the same parse

## Notes
- NIT: scripts/board.html:1499: `statusLine()` is correct and tested, but its comment says "wouldn't load" without naming `reload_error`'s source in `board.py`. It does name `st.reload_error`, so I'm leaving it as is. {docs S low}
- Done well: R15's `reads` list plus the control that shows the stand-ins bite; R13's `STUB_FAIL` pattern, which proves each step's exit isn't lost; the `## Can it fail` table, which names a mutation and its outcome for every rewrite.
- Not run: `checks.md`'s sections, since the landing runs them (`factory.py accept`), and the gate. I read the gate's record only.
