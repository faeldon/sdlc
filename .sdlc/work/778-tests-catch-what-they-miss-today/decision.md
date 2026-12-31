DECISION: READY

**Why:** All five parts of the intent are built, and each new test has been shown to fail when the thing it guards is broken. The gate record is green. Both reviewers returned PASS with only nits. The diff touches tests and two AGENTS.md paragraphs, and no plugin script changed.

**Open items:** None. Neither reviewer left a CHANGE.

**Decisions to confirm:** None. There is no `decisions.md`, and no defaults or blocking lines are open.

**What the person should see at the landing:**
- SHOWN: the two reviewer nits are not in `notes.md`, so they carry no undone line. The code reviewer's nit is that `_sayings()` reads only plain `ast.Assign` constants, so an annotated one (`X: str = ...`) would escape the scan. The docs reviewer's nit is that AGENTS.md's "a plain `git grep` misses some" gives no count. Both are low-value and can be filed or left.
- SHOWN: the reviewers ran no tests themselves. They relied on the gate record and the builder's evidence.

**For the person at ship:** Look first at `tests/test_modules.py`, where `test_every_write_saying_so_is_listed` and `test_the_reverse_scan_finds_an_unlisted_write` are new, then at the two AGENTS.md paragraphs. No published interface is touched.

- IMPACT: none — only tests and an AGENTS.md paragraph changed, and nothing a host receives did.

**Undone items:** `notes.md` doesn't exist, so there are no unticked items.
