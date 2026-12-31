VERDICT: PASS

## Notes

All twelve requirements have code. R1–R9 each have a test that fails without the code, and R10–R12 have `checks.md` sections, which I read but did not run. I found no Critical or Required finding.

- **R1 (`"none"` accepted):** `_apply_config()` takes `DIRECT_NOBODY`. `direct_reading()` returns early for it, before the role read and the tracker lookup. The close `--check` assertion in `test_a_direct_that_names_nobody_reads_no_role_and_offers_nothing` covers the close path too.
- **Other readers of `git.direct`:** I grepped `scripts/` and `plugins/factory/scripts/`. Only `direct_reading()` compares the floor by role (`ROLES.index`), and `"none"` never reaches that line. The factory's `CLOSE_KEYS` copy only names the key.
- **R2–R4 (asking once):** `direct_unchosen()` reads the file alone, like `land_unchosen()`. It feeds readiness and `setup_nudge()` only when the record is older than the plugin. A `direct = "bogus"` key holds the key, so it isn't asked again, and it correctly reports "nobody lands directly".
- **R5 and R6 (`pr-check` stays read-only):** `_merge_requirements()` makes one read that `_required_line()` and `_waits_line()` share. The old `required_checks()` has no callers left. `_writes()` in the test is a good, broad filter.
- **R8 (`allow-auto-merge`):** it refuses for each case before any write, and reads the setting back after the PATCH. The fake `gh`'s `refused` and `ignored` states make both failure paths testable.
- **R9 (only setup runs it):** the guard test greps the side files of every other skill too, and asserts the factory's `factory.py` is among the files it reads, so it can't pass on an empty list.
- **D1** moves R11's Step 4–6 detail into `drafts.md`. That is a fair way to keep `SKILL.md` within its line budget, and the `checks.md` greps follow the text to where it now lives.

- NIT: scripts/land_change.py:1946: `_pr_defaults()`'s docstring breaks after "account;" and starts "else, with the setting not on…" on a line of its own; reflow it into the sentence {style S low}
- NIT: scripts/land_change.py:2064: on a repo with `land = "pr"` and `direct` set to a role, `pr-check --setup` reads the role twice, once in `direct_reading()` and once in `_pr_defaults()`. R7 says "once". Setup only runs `--setup` while `direct` is unset, so this is rare. `_pr_defaults()` could reuse `report["direct"]["role"]` when it has one {cost S low}
- NIT: skills/setup/drafts.md:288: Step 5 runs `allow-auto-merge` "after `setup-commit`", but doesn't say what happens when Step 4's `--check` refused and the yes approved no commit (SKILL.md says to leave `setup-commit` out then). One clause saying whether the clause's write still runs would settle it {docs S med}

Tests I ran, one worker each (`SDLC_CPUS=1`): `uv run --group dev pytest -q -n 1` over `tests/test_pull_request.py`, `test_readiness.py`, `test_setup_lifecycle.py`, `test_land_direct_train.py`, `test_skills.py`, `test_feature_map.py` and `test_config_resolution.py`, limited by `-k` to the auto-merge, wait-on, writes, `pr_defaults`, assumed-tracker, direct, nudge, ready, advice and feature-map tests. 198 passed. I did not run the gate or the `checks.md` sections. I read the gate record `build/round-1.gate.md`: PASS, `Scope: round`, exit 0.
