VERDICT: PASS

## Notes

**Trust boundaries and STRIDE.** Untrusted data reaches this change in three places:

1. **The intent's `depends_on:` ids**, from the change's branch.
2. **The rows of `runs/ready-waits.jsonl`.** The factory writes this file, but the builder has Write and could edit it.
3. **`Close` commit subjects and times on the base branch**, read through `_close_times()`.

All three end up in one place: a number of minutes in the `Sdlc-Lead` trailer.

- **Tampering.** This is the only category that applies. A builder could forge a handback row, or a dependency could be named in `depends_on:`, to move minutes from `wait_rest` into `wait_handed` or `wait_depends`. It can't push them anywhere else. `ready_split()` clips each span to `ready..end` and caps it at what the earlier causes leave. The older fields can't change, the parts still add up to `ready_wait`, and nothing negative can come out. Forging `checks` rows already gives an agent the same power over these figures, so this adds no new reach. Nothing makes a decision or a hold from the mark.
- **Spoofing, repudiation, elevation of privilege.** No new identity, permission or action. The mark only measures, and autopilot has no new path through it.
- **Information disclosure.** Only numbers and fixed field names go into the trailer. If a read fails, its message, `lead: <type>: <message>` cut to 200 characters, goes into close's `errors` report, never into a trailer. That matches how `_lead_line()` already handles failures.
- **Denial of service.** None. Bad input can't stop measuring:
  - `_json_rows()` drops lines that aren't JSON objects.
  - `_run_time()` returns None for any bad `at`.
  - Anything else that raises, such as comparing a naive time with an aware one, is caught by the new `try` in `_ready_split()`. That drops only the two new causes (R8).

**Injection.** All the new reads are git calls given as an argument list through `sdlc._git()`, with no shell: `git log --first-parent <trunk>` in the existing `_close_times()`, and the `git show <branch>:<folder>/...` that `_ready_split()` already makes. `trunk` comes from the config that `measure_change()` was already given (`cfg["git"]["base"]`), not from the change. Ids are matched with `names_change()`, not by prefix. Nothing reaches `eval`, a template or a shell.

**The factory's write.** `cmd_stage` appends one fixed-shape JSON row to `<change folder>/runs/ready-waits.jsonl`. The folder is the one the command already resolved, and the row's values are a constant and `_utc_now()`. It writes UTF-8 with `newline="\n"`. It deletes and overwrites nothing, and commits nothing.

**Not this change's concern.** No secrets, dependencies, authorisation or destructive operations are touched. No prompt or model output is used as a boundary.

**What is done well:** the new causes take time only from what the older causes leave, so every older field and the sum are kept by construction. Reading the new records sits in its own `try`, so measuring still never refuses.

**What I checked:** I read `intent.md`, `spec.md`, `checks.md`, the full script diff (`closing.py`, `metrics.py`, `run_records.py`, `retro.py`, `factory.py`, the factory README) and the round-1 gate record. The record shows PASS for `./check.sh --round`, with scope `round` and exit 0. I also read `_close_times()`, `_branch_files()`, `_run_time()`, `_json_rows()` and `sdlc._git()`. I ran no tests and did not run the gate.

- NIT: scripts/closing.py:441: each handback row's `at` is taken as given, so a forged row moves `rest` minutes into `wait_handed`. It's bounded by the window and matches how `checks` rows are trusted. A line in the docstring saying the split trusts the branch's own rows would make that explicit {docs S low}
