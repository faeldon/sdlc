VERDICT: PASS

The change meets all eleven requirements, and I found nothing that blocks it.

- **Gate and acceptance:** the landing gate (`land-1.gate.md`) is green. The `checks.md` sections passed at `land-accept.md`, including *The clause uses the script's words*.
- **R1, tracker:** `nameWithOwner` is added to the same GraphQL query, so there is no extra `gh` call. `repo` is None on both failure paths (`github.py` `_allows`).
- **R2, R3, offer and preview:** `_pr_defaults` offers the clause only when the setting is off, the account is an admin and `repo` was read. When only the name is missing, `do` says the name couldn't be read.
- **R4 to R6, write:** `cmd_allow_auto_merge` checks the shape of `--repo` before any `gh` call. It then reads the settings and refuses a name mismatch before the already-on check. The tracker PATCHes `repos/{repo}`.
- **R7 to R9, skill text:** `skills/setup/drafts.md` follows what the spec asks for. Step 4 uses `auto_merge.preview` word for word and Step 5 runs `allow-auto-merge --repo <repo>`. Step 5 also says the write runs whether or not `setup-commit` ran. Step 6 names the repo and covers the no-commit case.
- **R10, `SKILL.md`:** it is not touched.
- **R11, docs:** the diff updates `CONTRIBUTING.md`, with the `repo` key and the new `allow_auto_merge(repo, timeout)` signature. It also touches `docs/REFERENCE.md` and `docs/FEATURES.md`. I read only the `CONTRIBUTING.md` hunk and the rest is the docs reviewer's.
- **Landing resolution:** the one conflict, in `docs/CONTRIBUTING.md`, merged cleanly.

## Notes
- NIT: skills/setup/drafts.md:97: the Step 2 `pr_defaults` line, which this change reflowed, now runs past 100 columns, unlike the lines around it. The wrap could be redone. {style S low}
- Done well: the name comes from the same reading that judges the offer, so the yes and the write can't name different repos. `--repo` is validated before any call, and a mismatch is refused before the already-on check, so it is never reported as `changed: false`.
- I ran no tests. I read the diff and the gate and accept records.
