Checks are done: I've read the diff, the intent, the decisions and the gate record, and I'm writing up the verdict now.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** There are three new inputs: the tip change's earlier `build/land-<k>.build.md` records, which live in the change's worktree where an agent could write them; the base branch's `build_when`, `build` and `[review] sensitive`; and what git reports about the stacked commits.

- **Spoofing or tampering with the build record.** `_reusable_build()` reads a record only when `factory.vouched()` accepts it. It skips an attempt that was itself a reuse (`_reused_attempts()`), so a chain of reuses can't launder a build that never ran. The attempt's `command` must equal the base branch's `[commands] build` as it stands. A forged or hand-edited record therefore can't produce a reuse. `_reuse_build()` records the vouch through `factory._vouch()` before writing the file, so the reused attempt it writes is vouched the same way as a build attempt that ran. `_read_builds()` still flags any unvouched current record as forged.
- **Injection into git.** `attempt['build']` passed `BUILD_RE` (`^[0-9a-f]+$`), and `commit`, `stacked` and `base_tip` come from git or the train's state. None of them can begin with `-`, and every call uses an argument list with no shell. Paths come from `diff -z`, so git's quoting can't hide a path.
- **Elevation: does a reuse skip a slow gate it shouldn't?**
  - `_stack_matches()` requires exactly `len(live)` commits above the same `base_tip`, with each change's folder appearing at its own position.
  - The diff runs across the whole tree, from the green commit to the tip's stacked commit. A fix to a lower change in the stack is therefore judged as well.
  - The diff is matched against `build_when` and the sensitive list, both read from the base branch, never from the checkout.
  - When `build_when` is unset or not a valid regex, the function returns None and the build runs, the same way `build_due()` errs.
  - If the newest green build's diff hits a `build_when` or sensitive path, it returns None rather than falling back to an older attempt. That's the conservative choice.
  - Paths under the change folders are left out, the same way `_changed_with_fork()` leaves them out for `build_due()`, so the rule stays consistent and isn't loosened.
- **Repudiation.** The reused attempt records where it came from (`Reused: land-<k> attempt <i>, build <sha>`). The loop prints `train: build reused from …`, and the record has no `Seconds:` line, so it can't pass as an attempt that ran.
- **Denial of service.** A vouch that fails becomes a train `stop` with a reason, never a silent PASS.

**Medium, Low and Info.**
- (Info) A reuse trusts that the host's build depends only on the files in the repo. A build that also reads outside state (a network fetch, a toolchain on the machine) is not run again after a fix that matches nothing. This is the intended behaviour, it's documented in REFERENCE.md and the README, and `check` still runs every time. It isn't exploitable.
- (Info) D1 searches earlier landing rounds' records rather than only the running train's. On security this is the same either way, because every record it reads is checked by `vouched()`.

**What's done well.** The function falls back to running the build in full on every path where it can't be sure. The ledger is written before the record. The base branch stays the only source of policy.

**What I checked.** I read `git diff` and `git status`, `intent.md`, `decisions.md`, and the round-1 gate record (validation passed). I compared `build_due()`, `_changed_with_fork()`, `BUILD_RE`, `read_gate_file()` and `_read_builds()` with the new code. I ran no tests: the gate is green and no claim here needed one.
